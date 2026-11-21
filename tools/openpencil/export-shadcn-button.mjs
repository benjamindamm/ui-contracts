import assert from "node:assert/strict"
import { createHash } from "node:crypto"
import { mkdir, readFile, writeFile } from "node:fs/promises"
import { resolve } from "node:path"
import { pathToFileURL } from "node:url"
import { SceneGraph, exportFigFile, fontManager, parseFigFile } from "./node_modules/@open-pencil/core/dist/index.js"
import { headlessRenderNodes, initCanvasKit } from "./node_modules/@open-pencil/core/dist/io/formats/raster/headless.js"

const repo = new URL("../../", import.meta.url)
const output = process.argv[2]
assert.ok(process.argv.length <= 3, "Usage: node export-shadcn-button.mjs [new-output-directory]")
const target = output ? pathToFileURL(resolve(output) + "/") : new URL("libraries/shadcn/components/button/", repo)
const tokenPath = "libraries/shadcn/figma/token-observations.json"
const observationPath = "libraries/shadcn/components/button/figma/figma-observations.json"
const fontPath = "apps/shadcn-react/node_modules/@fontsource-variable/inter/files/inter-latin-wght-normal.woff2"
const read = (path) => readFile(new URL(path, repo))
const hash = (bytes) => createHash("sha256").update(bytes).digest("hex")
const arrayBuffer = (bytes) => Uint8Array.from(bytes).buffer
const [tokenBytes, observationBytes, font] = await Promise.all(
  [tokenPath, observationPath, fontPath].map(read)
)
const { button, palette, theme } = JSON.parse(tokenBytes)
const observations = JSON.parse(observationBytes)
assert.equal(hash(await read(".figma-pool/shadcn.fig")), observations.sha256)

function color(token) {
  const { components: [r, g, b], alpha: a } = token.$value
  return { r, g, b, a }
}

const paint = (color) => ({ type: "SOLID", color, opacity: 1, visible: true })
const modeColor = (mode, name) => color(palette[theme[mode][name].$value.slice(9, -1)])

const graph = new SceneGraph()
const page = graph.getPages()[0]
graph.updateNode(page.id, { name: "shadcn/ui · Button" })
const board = graph.createNode("FRAME", page.id, {
  name: "Button · Light und Dark", x: 0, y: 0, width: 808, height: 410,
  fills: [paint({ r: 0.96, g: 0.96, b: 0.96, a: 1 })],
})

function text(parent, value, bounds, size, weight, ink, align = "LEFT", lineHeight = Math.ceil(size * 1.4)) {
  return graph.createNode("TEXT", parent, {
    name: value, text: value, ...bounds, fontFamily: "Inter", fontSize: size,
    fontWeight: weight, lineHeight, textAlignHorizontal: align,
    textAlignVertical: "CENTER", textAutoResize: "NONE", fills: [paint(ink)],
  })
}

text(board.id, "shadcn/ui · Button", { x: 24, y: 22, width: 760, height: 38 }, 27, 700, modeColor("light", "foreground"))
text(board.id, "Acht Muster aus dem Figma-Draft", { x: 24, y: 65, width: 760, height: 20 }, 13, 400, modeColor("light", "foreground"))

const cases = [
  ["3217", "XS"], ["3143", "SM"], ["3173", "Default"], ["3188", "LG"],
  ["3212", "Hover"], ["3227", "Focus"], ["3195", "Disabled"], ["3166", "Outline"],
]
const expected = []
for (const [index, mode] of ["light", "dark"].entries()) {
  const panel = graph.createNode("FRAME", board.id, {
    name: mode === "light" ? "Light" : "Dark",
    x: 24, y: 102 + index * 150, width: 760, height: 134, cornerRadius: 12,
    fills: [paint(modeColor(mode, "background"))],
  })
  text(panel.id, panel.name, { x: 18, y: 10, width: 720, height: 22 }, 15, 700, modeColor(mode, "foreground"))

  for (const [index, [id, caption]] of cases.entries()) {
    const sample = observations.samples.find((node) => node.id === `1872:${id}`)
    const x = 18 + index * 91
    text(panel.id, caption, { x, y: 95, width: 85, height: 18 }, 12, 400, modeColor(mode, "foreground"))
    const outline = caption === "Outline"
    const focus = caption === "Focus"
    const name = `${mode} / ${caption} / ${sample.id}`
    const frame = graph.createNode("FRAME", panel.id, {
      name, x, y: 64 - sample.height / 2, width: sample.width, height: sample.height,
      cornerRadius: sample.cornerRadius[0], opacity: sample.opacity ?? 1, clipsContent: false,
      fills: [paint(modeColor(mode, outline ? "background" : "primary"))],
      strokes: outline || focus
        ? [{ ...paint(modeColor(mode, focus ? "ring" : "border")), weight: button.borderWidth.$value.value, align: "INSIDE" }]
        : [],
      effects: focus ? [{
        type: "DROP_SHADOW", visible: true, color: color(button.focusShadow),
        offset: { x: 0, y: 0 }, radius: 0, spread: button.focusSpread.$value.value,
      }] : [],
    })
    const small = caption === "XS" || caption === "SM"
    text(frame.id, "Button", { x: 0, y: 0, width: sample.width, height: sample.height },
      button[small ? "fontSizeSmall" : "fontSize"].$value.value, button.fontWeight.$value,
      modeColor(mode, outline ? "foreground" : "primaryForeground"), "CENTER",
      button[small ? "lineHeightSmall" : "lineHeight"].$value.value)
    expected.push({ name, width: frame.width, height: frame.height, opacity: frame.opacity, radius: frame.cornerRadius })
  }
}

await initCanvasKit()
for (const style of ["Regular", "Medium", "Bold"]) {
  fontManager.markLoaded("Inter", style, arrayBuffer(font), "fontsource:" + hash(font))
}

const fig = await exportFigFile(graph)
const readback = await parseFigFile(arrayBuffer(fig), { populate: "all" })
const nodes = [...readback.getAllNodes()]
for (const sample of expected) {
  const node = nodes.find(({ name }) => name === sample.name)
  assert.ok(node, sample.name)
  assert.deepEqual([node.width, node.height, node.cornerRadius], [sample.width, sample.height, sample.radius])
  assert.ok(Math.abs(node.opacity - sample.opacity) < 0.00001, sample.name)
  assert.equal(readback.getNode(node.childIds[0]).text, "Button")
}
const renderPage = readback.getPages()[0]
const png = Buffer.from(await headlessRenderNodes(readback, renderPage.id, renderPage.childIds, { scale: 2, format: "PNG" }))
assert.deepEqual([png.readUInt32BE(16), png.readUInt32BE(20)], [1616, 820])
const inputs = Object.fromEntries([[tokenPath, tokenBytes], [observationPath, observationBytes], [fontPath, font]].map(
  ([path, bytes]) => [path, hash(bytes)]
))
inputs[".figma-pool/shadcn.fig"] = observations.sha256
const outputs = { "button.fig": hash(fig), "preview.png": hash(png) }
if (output) {
  await mkdir(target)
  await mkdir(new URL("validation/", target))
}
for (const [name, bytes] of [
  ["button.fig", fig], ["preview.png", png],
  ["validation/preview-check.json", JSON.stringify({ inputs, outputs, samples: expected.length, pngSize: [1616, 820] }, null, 2) + "\n"],
]) {
  await writeFile(new URL(name, target), bytes, { flag: "wx" })
}
