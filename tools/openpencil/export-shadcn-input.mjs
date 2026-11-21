import assert from "node:assert/strict"
import { createHash } from "node:crypto"
import { mkdir, readFile, writeFile } from "node:fs/promises"
import { resolve } from "node:path"
import { pathToFileURL } from "node:url"
import { SceneGraph, exportFigFile, fontManager, parseFigFile } from "./node_modules/@open-pencil/core/dist/index.js"
import { headlessRenderNodes, initCanvasKit } from "./node_modules/@open-pencil/core/dist/io/formats/raster/headless.js"

const repo = new URL("../../", import.meta.url)
const component = "libraries/shadcn/components/input/"
const output = process.argv[2]
assert.ok(process.argv.length <= 3, "Usage: node export-shadcn-input.mjs [new-output-directory]")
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
const { input: tokens, palette, theme } = JSON.parse(inputs[0])
const observations = JSON.parse(inputs[1])
const { stories } = JSON.parse(inputs[2])
const font = inputs[3]
const source = ".figma-pool/shadcn.fig"
assert.equal(hash(await read(source)), observations.sha256)

const graph = new SceneGraph()
const page = graph.getPages()[0]
graph.updateNode(page.id, { name: "shadcn/ui · Input" })
const color = ({ $value: { components: [r, g, b], alpha: a } }) => ({ r, g, b, a })
const solid = (color) => ({ type: "SOLID", color, opacity: 1, visible: true })
const swatch = (mode, name) => palette[theme[mode][name].$value.slice("{palette.".length, -1)]
const board = graph.createNode("FRAME", page.id, {
  name: "Input · Light und Dark", x: 0, y: 0, width: 784, height: 528,
  fills: [solid({ r: 0.96, g: 0.96, b: 0.96, a: 1 })],
})
function text(parent, value, x, y, width, fontSize, weight, ink) {
  graph.createNode("TEXT", parent.id, {
    name: value, text: value, x, y, width, height: fontSize * 1.5,
    fontFamily: "Inter", fontSize, fontWeight: weight,
    textAutoResize: "NONE", fills: [solid(ink)],
  })
}
text(board, "shadcn/ui · Input", 24, 16, 720, 25, 700, color(swatch("light", "foreground")))

const expected = []
for (const [modeIndex, mode] of ["light", "dark"].entries()) {
  const ink = color(swatch(mode, "foreground"))
  const panel = graph.createNode("FRAME", board.id, {
    name: mode, x: 24 + modeIndex * 376, y: 64, width: 360, height: 440, cornerRadius: 12,
    fills: [solid(color(swatch(mode, "background")))],
  })
  text(panel, mode === "light" ? "Light" : "Dark", 20, 9, 300, 14, 700, ink)
  for (const [index, story] of stories.entries()) {
    const sample = observations.componentSet.children.find((node) => node.id === story.view.figmaNode)
    const x = 20
    const y = 48 + index * 54
    const name = `${mode} / ${story.id} / ${sample.id}`
    const opacity = sample.opacity ?? 1
    const stroke = sample.strokes[0].variable
    const effect = sample.effects?.[0]
    const fill = story.inputs.disabled ? tokens.disabledFill : swatch(mode, sample.fills[0].variable)
    const fillColor = color(fill)
    const frame = graph.createNode("FRAME", panel.id, {
      name, x, y, width: sample.width, height: sample.height,
      cornerRadius: sample.cornerRadius[0], opacity,
      fills: [{ ...solid({ ...fillColor, a: 1 }), opacity: fillColor.a }],
      strokes: [{ ...solid(color(swatch(mode, stroke))), weight: tokens.borderWidth.$value.value, align: "INSIDE" }],
      effects: effect ? [{
        type: "DROP_SHADOW", visible: true,
        color: color(story.inputs.value ? tokens.focusShadow : tokens.emptyFocusShadow),
        offset: { x: effect.offset[0], y: effect.offset[1] },
        radius: effect.radius, spread: effect.spread ?? 0,
      }] : [],
    })
    const visibleText = story.inputs.value || story.inputs.placeholder
    const padding = tokens.paddingInline.$value.value
    text(frame, visibleText, padding, (sample.height - tokens.lineHeight.$value.value) / 2,
      sample.width - padding * 2, tokens.fontSize.$value.value, tokens.fontWeight.$value,
      color(swatch(mode, story.inputs.value ? "foreground" : "mutedForeground")))
    expected.push({ name, opacity, sample, visibleText, fillOpacity: fillColor.a })
    text(panel, story.id, x, y - 17, 280, 11, 400, ink)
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
  assert.equal(node.fills[0].opacity, sample.fillOpacity)
  assert.equal(node.cornerRadius, sample.sample.cornerRadius[0])
  assert.equal(node.childIds.length, 1)
  assert.equal(readback.getNode(node.childIds[0]).text, sample.visibleText)
}
const renderPage = readback.getPages()[0]
const png = Buffer.from(await headlessRenderNodes(readback, renderPage.id, renderPage.childIds, { scale: 2, format: "PNG" }))
const pngSize = [1568, 1056]
assert.deepEqual([png.readUInt32BE(16), png.readUInt32BE(20)], pngSize)
if (output) {
  await mkdir(target)
  await mkdir(new URL("validation/", target))
}
const receipt = {
  inputs: { ...Object.fromEntries(inputPaths.map((path, index) => [path, hash(inputs[index])])), [source]: observations.sha256 },
  outputs: { "input.fig": hash(fig), "preview.png": hash(png) },
  samples: expected.length, pngSize,
}
for (const [name, bytes] of [
  ["input.fig", fig], ["preview.png", png],
  ["validation/preview-check.json", JSON.stringify(receipt, null, 2) + "\n"],
]) {
  await writeFile(new URL(name, target), bytes, { flag: "wx" })
}
