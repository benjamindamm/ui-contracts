/** Syntax/selector inventory and readable serialization with the pinned parser. */
import { readFileSync } from "node:fs";
import { parse, generate } from "../validation/node_modules/css-tree/lib/index.js";

const selectors = [];
const properties = {};
const defaultProperties = {};
const imports = [];
const ast = parse(readFileSync(process.argv[2], "utf8"), {
  parseCustomProperty: true,
  onParseError(error) { throw error; },
});

function inventory(nodes) {
  for (const node of nodes || []) {
    if (node.type === "Rule") {
      if (node.prelude.type !== "SelectorList") throw Error("Unsupported rule prelude");
      const names = [...node.prelude.children].map(selector => generate(selector));
      selectors.push(...names);
      for (const declaration of node.block.children) {
        if (declaration.type !== "Declaration" || !declaration.property.startsWith("--")) continue;
        properties[declaration.property] = generate(declaration.value);
        if (names.includes(":root")) defaultProperties[declaration.property] = generate(declaration.value);
      }
    } else if (node.type === "Atrule") {
      if (node.name === "import") imports.push(generate(node.prelude));
      if (node.block && !/keyframes$/i.test(node.name)) inventory(node.block.children);
    }
  }
}

function format(nodes, depth = 0) {
  const indent = "  ".repeat(depth);
  const lines = [];
  for (const node of nodes || []) {
    if (node.type === "Rule") {
      const prelude = node.prelude.type === "SelectorList"
        ? [...node.prelude.children].map(selector => generate(selector)).join(",\n" + indent)
        : generate(node.prelude);
      lines.push(indent + prelude + " {", format(node.block.children, depth + 1), indent + "}", "");
    } else if (node.type === "Declaration") {
      lines.push(indent + node.property + ": " + generate(node.value) + (node.important ? " !important" : "") + ";");
    } else if (node.type === "Atrule") {
      const prelude = "@" + node.name + (node.prelude ? " " + generate(node.prelude) : "");
      if (node.block) lines.push(indent + prelude + " {", format(node.block.children, depth + 1), indent + "}", "");
      else lines.push(indent + prelude + ";", "");
    } else if (node.type === "Comment") lines.push(indent + "/*" + node.value + "*/");
  }
  return lines.join("\n");
}

if (process.argv.includes("--format")) process.stdout.write(format(ast.children).trim() + "\n");
else {
  inventory(ast.children);
  process.stdout.write(JSON.stringify({ selectors, properties, defaultProperties, imports }));
}
