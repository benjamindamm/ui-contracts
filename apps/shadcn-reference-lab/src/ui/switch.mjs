"use client";
import { jsx as _jsx } from "react/jsx-runtime";
import { Switch as SwitchPrimitive } from "@base-ui/react/switch";
import { cn } from "cn";
function Switch({ className, size = "default", ...props }) {
    return (_jsx(SwitchPrimitive.Root, { "data-slot": "switch", "data-size": size, className: cn("cn-switch peer group/switch relative inline-flex items-center transition-all outline-none after:absolute after:-inset-x-3 after:-inset-y-2 data-disabled:cursor-not-allowed data-disabled:opacity-50", className), ...props, children: _jsx(SwitchPrimitive.Thumb, { "data-slot": "switch-thumb", className: "cn-switch-thumb pointer-events-none block ring-0 transition-transform" }) }));
}
export { Switch };
