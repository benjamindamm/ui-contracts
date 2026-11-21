"use client";
import { jsx as _jsx, Fragment as _Fragment, jsxs as _jsxs } from "react/jsx-runtime";
import * as React from "react";
import { cva } from "class-variance-authority";
import { cn } from "cn";
import { Button } from "./button.mjs";
import { IconPlaceholder } from "../icon-placeholder.mjs";
const codeBlockVariants = cva("cn-code-block group/code-block relative flex w-full min-w-0 flex-col overflow-hidden", {
    variants: {
        variant: {
            default: "cn-code-block-variant-default",
            destructive: "cn-code-block-variant-destructive",
        },
    },
    defaultVariants: {
        variant: "default",
    },
});
function CodeBlock({ className, variant = "default", size = "default", ...props }) {
    return (_jsx("div", { "data-slot": "code-block", "data-variant": variant, "data-size": size, className: cn(codeBlockVariants({ variant }), className), ...props }));
}
function CodeBlockHeader({ className, ...props }) {
    return (_jsx("div", { "data-slot": "code-block-header", className: cn("cn-code-block-header flex min-w-0 shrink-0 items-center *:has-[>[data-slot=code-block-title]]:min-w-0", className), ...props }));
}
function CodeBlockTitle({ className, ...props }) {
    return (_jsx("div", { "data-slot": "code-block-title", className: cn("cn-code-block-title min-w-0 truncate [&_svg]:pointer-events-none [&_svg]:inline-block [&_svg]:align-middle", className), ...props }));
}
function CodeBlockActions({ className, ...props }) {
    return (_jsx("div", { "data-slot": "code-block-actions", className: cn("cn-code-block-actions ms-auto flex shrink-0 items-center [[data-slot=code-block]>&]:absolute [[data-slot=code-block]>&]:z-10 [[data-slot=code-block]>&]:opacity-0 [[data-slot=code-block]>&]:transition-opacity [[data-slot=code-block]>&]:group-focus-within/code-block:opacity-100 [[data-slot=code-block]>&]:group-hover/code-block:opacity-100 [[data-slot=code-block]>&]:pointer-coarse:opacity-100", className), ...props }));
}
function CodeBlockCopyButton({ value, variant = "ghost", size = "icon-xs", className, onClick, ...props }) {
    const [copied, setCopied] = React.useState(false);
    React.useEffect(() => {
        if (!copied) {
            return;
        }
        const timeout = setTimeout(() => setCopied(false), 2000);
        return () => clearTimeout(timeout);
    }, [copied]);
    return (_jsxs(_Fragment, { children: [_jsx(Button, { "data-slot": "code-block-copy-button", "data-copied": copied || undefined, variant: variant, size: size, "aria-label": copied ? "Copied" : "Copy", className: cn("cn-code-block-copy-button", className), onClick: (event) => {
                    onClick?.(event);
                    navigator.clipboard
                        .writeText(value)
                        .then(() => setCopied(true))
                        .catch(() => { });
                }, ...props, children: copied ? (_jsx(IconPlaceholder, { lucide: "CheckIcon", tabler: "IconCheck", hugeicons: "Tick02Icon", phosphor: "CheckIcon", remixicon: "RiCheckLine" })) : (_jsx(IconPlaceholder, { lucide: "CopyIcon", tabler: "IconCopy", hugeicons: "Copy01Icon", phosphor: "CopyIcon", remixicon: "RiFileCopyLine" })) }), _jsx("span", { "aria-live": "polite", className: "sr-only", children: copied ? "Copied" : "" })] }));
}
function CodeBlockContent({ className, children, style, wrap = false, lineNumbers = false, startLine = 1, ...props }) {
    return (_jsx("pre", { "data-slot": "code-block-content", "data-wrap": wrap || undefined, "data-numbered": lineNumbers || undefined, dir: "ltr", tabIndex: 0, style: { counterReset: `line ${startLine - 1}`, ...style }, className: cn("cn-code-block-content min-h-0 min-w-0 scroll-fade-x scrollbar-thin overflow-auto text-start font-mono outline-none data-wrap:scroll-fade-y data-wrap:wrap-break-word data-wrap:whitespace-pre-wrap", className), ...props, children: _jsx("code", { "data-slot": "code-block-code", className: "cn-code-block-code grid min-h-lh min-w-max content-start in-data-numbered:grid-cols-[auto_1fr] in-data-wrap:min-w-0", children: lineNumbers && typeof children === "string"
                ? children
                    .replace(/\n$/, "")
                    .split("\n")
                    .map((line, index) => (_jsx(CodeBlockLine, { children: line }, index)))
                : children }) }));
}
const codeBlockLineVariants = cva("cn-code-block-line relative block min-h-lh after:absolute after:top-0 after:select-none in-data-numbered:col-span-2 in-data-numbered:grid in-data-numbered:grid-cols-subgrid in-data-numbered:[counter-increment:line] in-data-numbered:before:content-[counter(line)] in-data-numbered:before:select-none in-data-numbered:supports-[content:counter(line)_/_'']:before:content-[counter(line)_/_'']", {
    variants: {
        variant: {
            default: "cn-code-block-line-variant-default",
            added: "cn-code-block-line-variant-added",
            removed: "cn-code-block-line-variant-removed",
            highlighted: "cn-code-block-line-variant-highlighted",
        },
    },
    defaultVariants: {
        variant: "default",
    },
});
function CodeBlockLine({ className, variant = "default", children, ...props }) {
    // An empty line holds a newline so copying a selection keeps blank lines.
    const empty = children === undefined ||
        children === null ||
        children === "" ||
        (Array.isArray(children) && children.length === 0);
    return (_jsx("span", { "data-slot": "code-block-line", "data-variant": variant, className: cn(codeBlockLineVariants({ variant }), className), ...props, children: _jsx("span", { "data-slot": "code-block-line-content", className: "min-w-0", children: empty ? "\n" : children }) }));
}
function CodeBlockFooter({ className, ...props }) {
    return (_jsx("div", { "data-slot": "code-block-footer", className: cn("cn-code-block-footer flex min-w-0 shrink-0 items-center", className), ...props }));
}
export { CodeBlock, CodeBlockHeader, CodeBlockTitle, CodeBlockActions, CodeBlockCopyButton, CodeBlockContent, CodeBlockLine, CodeBlockFooter, };
