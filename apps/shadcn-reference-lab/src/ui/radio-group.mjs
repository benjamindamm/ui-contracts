"use client";
import { jsx as _jsx } from "react/jsx-runtime";
import { Radio as RadioPrimitive } from "@base-ui/react/radio";
import { RadioGroup as RadioGroupPrimitive } from "@base-ui/react/radio-group";
import { cn } from "cn";
function RadioGroup({ className, ...props }) {
    return (_jsx(RadioGroupPrimitive, { "data-slot": "radio-group", className: cn("cn-radio-group w-full", className), ...props }));
}
function RadioGroupItem({ className, ...props }) {
    return (_jsx(RadioPrimitive.Root, { "data-slot": "radio-group-item", className: cn("cn-radio-group-item group/radio-group-item peer relative aspect-square shrink-0 border outline-none after:absolute after:-inset-x-3 after:-inset-y-2 disabled:cursor-not-allowed disabled:opacity-50", className), ...props, children: _jsx(RadioPrimitive.Indicator, { "data-slot": "radio-group-indicator", className: "cn-radio-group-indicator", children: _jsx("span", { className: "cn-radio-group-indicator-icon" }) }) }));
}
export { RadioGroup, RadioGroupItem };
