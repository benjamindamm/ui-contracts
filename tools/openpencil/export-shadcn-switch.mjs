import assert from "node:assert/strict"
import { createHash } from "node:crypto"
import { mkdir, readFile, writeFile } from "node:fs/promises"
import { resolve } from "node:path"
import { pathToFileURL } from "node:url"
import { SceneGraph, exportFigFile, fontManager, parseFigFile } from "./node_modules/@open-pencil/core/dist/index.js"
import { headlessRenderNodes, initCanvasKit } from "./node_modules/@open-pencil/core/dist/io/formats/raster/headless.js"

const repo = new URL("../../", import.meta.url)
const component = "libraries/shadcn/components/switch/"
const output = process.argv[2]
assert.ok(process.argv.length <= 3, "Usage: node export-shadcn-switch.mjs [new-output-directory]")
const target = output ? pathToFileURL(resolve(output) + "/") : new URL(component, repo)
const inputPaths = [
  "libraries/shadcn/figma/token-observations.json",
  component + "figma/figma-observations.json",
  component + "figma/source-specimens.json",
  "apps/shadcn-react/node_modules/@fontsource-variable/inter/files/inter-latin-wght-normal.woff2",
]
const read = (path) => readFile(new URL(path, repo))
const hash = (bytes) => createHash("sha256").update(bytes).digest("hex")
const arrayBuffer = (bytes) => Uint8Array.from(bytes).buffer
const inputs = await Promise.all(inputPaths.map(read))
const { switch: tokens, palette, theme } = JSON.parse(inputs[0])
const observations = JSON.parse(inputs[1])
const { stories } = JSON.parse(inputs[2])
const font = inputs[3]
const source = ".figma-pool/shadcn.fig"
assert.equal(hash(await read(source)), observations.sha256)

const graph = new SceneGraph()
const page = graph.getPages()[0]
graph.updateNode(page.id, { name: "shadcn/ui · Switch" })
const color = ({ $value: { components: [r, g, b], alpha: a } }) => ({ r, g, b, a })
const solid = (color) => ({ type: "SOLID", color, opacity: 1, visible: true })
const swatch = (mode, name) => palette[theme[mode][name].$value.slice("{palette.".length, -1)]
const board = graph.createNode("FRAME", page.id, {
  name: "Switch · Light und Dark", x: 0, y: 0, width: 776, height: 406,
  fills: [solid({ r: 0.96, g: 0.96, b: 0.96, a: 1 })],
})
function text(parent, value, x, y, width, fontSize, weight, ink) {
  graph.createNode("TEXT", parent.id, {
    name: value, text: value, x, y, width, height: fontSize * 1.5,
    fontFamily: "Inter", fontSize, fontWeight: weight,
    textAutoResize: "NONE", fills: [solid(ink)],
  })
}
text(board, "shadcn/ui · Switch", 24, 16, 720, 25, 700, color(swatch("light", "foreground")))

const expected = []
for (const [modeIndex, mode] of ["light", "dark"].entries()) {
  const ink = color(swatch(mode, "foreground"))
  const panel = graph.createNode("FRAME", board.id, {
    name: mode, x: 24, y: 64 + modeIndex * 164, width: 728, height: 150, cornerRadius: 12,
    fills: [solid(color(swatch(mode, "background")))],
  })
  text(panel, mode === "light" ? "Light" : "Dark", 16, 9, 400, 14, 700, ink)
  for (const [index, story] of stories.entries()) {
    const sample = observations.componentSet.children.find((node) => node.id === story.view.figmaNode)
    const thumb = sample.children[0]
    const x = 16 + (index % 6) * 117
    const y = 40 + Math.floor(index / 6) * 53
    const name = `${mode} / ${story.id} / ${sample.id}`
    const opacity = sample.opacity ?? 1
    const stroke = sample.strokes?.[0]?.variable
    const frame = graph.createNode("FRAME", panel.id, {
      name, x, y, width: sample.width, height: sample.height,
      cornerRadius: tokens.radius.$value.value, opacity,
      fills: [solid(color(swatch(mode, sample.fills[0].variable)))],
      strokes: stroke ? [{ ...solid(color(swatch(mode, stroke))), weight: tokens.focusWidth.$value.value, align: "INSIDE" }] : [],
    })
    const thumbColor = thumb.fills[0].variable === "primary-foreground" ? "primaryForeground" : "background"
    graph.createNode("FRAME", frame.id, {
      name: "Thumb", x: thumb.x, y: thumb.y, width: thumb.width, height: thumb.height,
      cornerRadius: tokens.radius.$value.value, fills: [solid(color(swatch(mode, thumbColor)))],
    })
    expected.push({ name, opacity, sample, thumb })
    text(panel, story.id, x, y + 23, 115, 10, 400, ink)
  }
}

await initCanvasKit()
for (const style of ["Regular", "Bold"]) {
  fontManager.markLoaded("Inter", style, arrayBuffer(font), "fontsource:" + hash(font))
}
const fig = await exportFigFile(graph)
const readback = await parseFigFile(arrayBuffer(fig), { populate: "all" })
const nodes = [...readback.getAllNodes()]
for (const sample of expected) {
  const node = nodes.find(({ name }) => name === sample.name)
  assert.ok(node, sample.name)
  assert.deepEqual([node.width, node.height], [sample.sample.width, sample.sample.height])
  assert.equal(node.opacity, sample.opacity)
  assert.equal(node.childIds.length, 1)
  const thumb = readback.getNode(node.childIds[0])
  assert.deepEqual([thumb.x, thumb.y, thumb.width, thumb.height],
    [sample.thumb.x, sample.thumb.y, sample.thumb.width, sample.thumb.height])
}
const renderPage = readback.getPages()[0]
const png = Buffer.from(await headlessRenderNodes(readback, renderPage.id, renderPage.childIds, { scale: 2, format: "PNG" }))
const pngSize = [1552, 812]
assert.deepEqual([png.readUInt32BE(16), png.readUInt32BE(20)], pngSize)
if (output) {
  await mkdir(target)
  await mkdir(new URL("validation/", target))
}
const receipt = {
  inputs: { ...Object.fromEntries(inputPaths.map((path, index) => [path, hash(inputs[index])])), [source]: observations.sha256 },
  outputs: { "switch.fig": hash(fig), "preview.png": hash(png) },
  samples: expected.length, pngSize,
}
for (const [name, bytes] of [
  ["switch.fig", fig], ["preview.png", png],
  ["validation/preview-check.json", JSON.stringify(receipt, null, 2) + "\n"],
]) {
  await writeFile(new URL(name, target), bytes, { flag: "wx" })
}
