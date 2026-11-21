"use client";
import { jsx as _jsx } from "react/jsx-runtime";
import * as React from "react";
import { cva } from "class-variance-authority";
import { cn } from "cn";
import { Button } from "./button.mjs";
import { Input } from "./input.mjs";
import { Textarea } from "./textarea.mjs";
function InputGroup({ className, ...props }) {
    return (_jsx("div", { "data-slot": "input-group", role: "group", className: cn("group/input-group cn-input-group relative flex w-full min-w-0 items-center outline-none has-[>textarea]:h-auto", className), ...props }));
}
const inputGroupAddonVariants = cva("cn-input-group-addon flex cursor-text items-center justify-center select-none", {
    variants: {
        align: {
            "inline-start": "cn-input-group-addon-align-inline-start order-first",
            "inline-end": "cn-input-group-addon-align-inline-end order-last",
            "block-start": "cn-input-group-addon-align-block-start order-first w-full justify-start",
            "block-end": "cn-input-group-addon-align-block-end order-last w-full justify-start",
        },
    },
    defaultVariants: {
        align: "inline-start",
    },
});
function InputGroupAddon({ className, align = "inline-start", ...props }) {
    return (_jsx("div", { role: "group", "data-slot": "input-group-addon", "data-align": align, className: cn(inputGroupAddonVariants({ align }), className), onClick: (e) => {
            if (e.target.closest("button")) {
                return;
            }
            e.currentTarget.parentElement?.querySelector("input")?.focus();
        }, ...props }));
}
const inputGroupButtonVariants = cva("cn-input-group-button flex items-center shadow-none", {
    variants: {
        size: {
            xs: "cn-input-group-button-size-xs",
            sm: "cn-input-group-button-size-sm",
            "icon-xs": "cn-input-group-button-size-icon-xs",
            "icon-sm": "cn-input-group-button-size-icon-sm",
        },
    },
    defaultVariants: {
        size: "xs",
    },
});
function InputGroupButton({ className, type = "button", variant = "ghost", size = "xs", ...props }) {
    return (_jsx(Button, { type: type, "data-size": size, variant: variant, className: cn(inputGroupButtonVariants({ size }), className), ...props }));
}
function InputGroupText({ className, ...props }) {
    return (_jsx("span", { className: cn("cn-input-group-text flex items-center [&_svg]:pointer-events-none", className), ...props }));
}
function InputGroupInput({ className, ...props }) {
    return (_jsx(Input, { "data-slot": "input-group-control", className: cn("cn-input-group-input flex-1", className), ...props }));
}
function InputGroupTextarea({ className, ...props }) {
    return (_jsx(Textarea, { "data-slot": "input-group-control", className: cn("cn-input-group-textarea flex-1 resize-none", className), ...props }));
}
export { InputGroup, InputGroupAddon, InputGroupButton, InputGroupText, InputGroupInput, InputGroupTextarea, };
