# React-Starter für die shadcn/ui-Übung

Voraussetzungen sind Node.js 24 und npm. Aus diesem Ordner starten:

```sh
npm ci
npm run dev -- --host 127.0.0.1 --port 5174 --strictPort
```

Vorschau unter [http://127.0.0.1:5174/](http://127.0.0.1:5174/). „Auslösen“ erhöht den Zähler, „Zurücksetzen“ setzt ihn auf null. Der deaktivierte Button dient dem Zustandsvergleich. Mit `d` lässt sich das Theme wechseln. `npm run build` erzeugt den Produktionsbuild.

## Quellenstand

Bibliothek [`shadcn`, Draft 0.1.0](../../libraries/shadcn/library.json). Die [Figma-Quellenkarte](../../libraries/shadcn/README.md) führt die Community-Kits. Der [Button-Draft](../../libraries/shadcn/components/button/README.md) bindet den lokalen Export. Die statischen Figma-Muster verwenden direkt die DTCG-Tokens und das Layout-CSS der Bibliothek. Inter wird lokal über Fontsource bereitgestellt. Die Vorschau nutzt Light und Dark für die belegten Farbvariablen.

Der interaktive Teil verwendet [Button aus der shadcn/ui-Registry](https://ui.shadcn.com/docs/components/base/button) mit Base UI und Nova. Schnittstelle und HTML-Semantik kommen aus der installierten Button-Implementierung. Die Gestaltung nutzt die generierten Theme-Variablen in `src/index.css`. Das Zählerverhalten und die Beschriftungen sind lokale Übungsentscheidungen in `src/App.tsx`.
