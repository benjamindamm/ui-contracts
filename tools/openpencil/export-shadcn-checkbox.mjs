import assert from "node:assert/strict"
import { createHash } from "node:crypto"
import { mkdir, readFile, writeFile } from "node:fs/promises"
import { resolve } from "node:path"
import { pathToFileURL } from "node:url"
import { SceneGraph, exportFigFile, fontManager, parseFigFile } from "./node_modules/@open-pencil/core/dist/index.js"
import { headlessRenderNodes, initCanvasKit } from "./node_modules/@open-pencil/core/dist/io/formats/raster/headless.js"
import { createSVGNodes } from "./node_modules/@open-pencil/core/dist/io/formats/svg/import.js"

const repo = new URL("../../", import.meta.url)
const component = "libraries/shadcn/components/checkbox/"
const output = process.argv[2]
assert.ok(process.argv.length <= 3, "Usage: node export-shadcn-checkbox.mjs [new-output-directory]")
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
const { checkbox, palette, theme } = JSON.parse(inputs[0])
const observations = JSON.parse(inputs[1])
const { stories } = JSON.parse(inputs[2])
const font = inputs[3]
const source = ".figma-pool/shadcn.fig"
assert.equal(hash(await read(source)), observations.sha256)

const graph = new SceneGraph()
const page = graph.getPages()[0]
graph.updateNode(page.id, { name: "shadcn/ui · Checkbox" })
const color = ({ $value: { components: [r, g, b], alpha: a } }) => ({ r, g, b, a })
const solid = (color) => ({ type: "SOLID", color, opacity: 1, visible: true })
const swatch = (mode, name) => palette[theme[mode][name].$value.slice("{palette.".length, -1)]
const size = checkbox.size.$value.value
const markSize = checkbox.indicatorSize.$value.value
const board = graph.createNode("FRAME", page.id, {
  name: "Checkbox · Light und Dark", x: 0, y: 0, width: 776, height: 302,
  fills: [solid({ r: 0.96, g: 0.96, b: 0.96, a: 1 })],
})
function text(parent, value, x, y, width, fontSize, weight, ink) {
  graph.createNode("TEXT", parent.id, {
    name: value, text: value, x, y, width, height: fontSize * 1.5,
    fontFamily: "Inter", fontSize, fontWeight: weight,
    textAutoResize: "NONE", fills: [solid(ink)],
  })
}
text(board, "shadcn/ui · Checkbox", 24, 16, 720, 25, 700, color(swatch("light", "foreground")))

const expected = []
for (const [modeIndex, mode] of ["light", "dark"].entries()) {
  const ink = color(swatch(mode, "foreground"))
  const panel = graph.createNode("FRAME", board.id, {
    name: mode, x: 24, y: 64 + modeIndex * 112, width: 728, height: 100, cornerRadius: 12,
    fills: [solid(color(swatch(mode, "background")))],
  })
  text(panel, mode === "light" ? "Light" : "Dark", 16, 9, 400, 14, 700, ink)
  for (const [index, story] of stories.entries()) {
    const sample = observations.componentSet.children.find((node) => node.id === story.view.figmaNode)
    assert.deepEqual([sample.width, sample.height], [size, size])
    const x = 16 + index * 117
    const name = `${mode} / ${story.id} / ${sample.id}`
    const focus = story.view.state === "focus"
    const opacity = sample.opacity ?? 1
    const stroke = sample.strokes?.[0]?.variable
    const frame = graph.createNode("FRAME", panel.id, {
      name, x, y: 39, width: size, height: size, cornerRadius: sample.cornerRadius, opacity,
      fills: [solid(color(swatch(mode, sample.fills[0].variable)))],
      strokes: stroke ? [{ ...solid(color(swatch(mode, stroke))), weight: checkbox.borderWidth.$value.value, align: "INSIDE" }] : [],
      effects: focus ? [{
        type: "DROP_SHADOW", visible: true, color: color(checkbox.focusShadow),
        offset: { x: 0, y: 0 }, radius: 0, spread: checkbox.focusSpread.$value.value,
      }] : [],
    })
    if (story.inputs.checked) {
      const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${markSize}" height="${markSize}" viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5" fill="none" stroke="${swatch(mode, "primaryForeground").$value.hex}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>`
      const mark = createSVGNodes(graph, frame.id, svg)
      assert.ok(mark, name)
      graph.updateNode(mark.id, { name: "lucide/check", fills: [], x: (size - markSize) / 2, y: (size - markSize) / 2 })
    }
    expected.push({ name, opacity, checked: story.inputs.checked })
    text(panel, story.id, x, 69, 115, 10, 400, ink)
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
  assert.deepEqual([node.width, node.height], [size, size])
  assert.equal(node.opacity, sample.opacity)
  assert.equal(node.childIds.length, sample.checked ? 1 : 0)
  if (sample.checked) {
    assert.equal(readback.getNode(node.childIds[0]).fills.length, 0)
  }
}
const renderPage = readback.getPages()[0]
const png = Buffer.from(await headlessRenderNodes(readback, renderPage.id, renderPage.childIds, { scale: 2, format: "PNG" }))
const pngSize = [1552, 604]
assert.deepEqual([png.readUInt32BE(16), png.readUInt32BE(20)], pngSize)
if (output) {
  await mkdir(target)
  await mkdir(new URL("validation/", target))
}
const receipt = {
  inputs: { ...Object.fromEntries(inputPaths.map((path, index) => [path, hash(inputs[index])])), [source]: observations.sha256 },
  outputs: { "checkbox.fig": hash(fig), "preview.png": hash(png) },
  samples: expected.length, pngSize,
}
for (const [name, bytes] of [
  ["checkbox.fig", fig], ["preview.png", png],
  ["validation/preview-check.json", JSON.stringify(receipt, null, 2) + "\n"],
]) {
  await writeFile(new URL(name, target), bytes, { flag: "wx" })
}
