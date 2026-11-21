"use client";
import { jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import * as React from "react";
import { cn } from "cn";
import { OTPInput, OTPInputContext } from "input-otp";
import { IconPlaceholder } from "../icon-placeholder.mjs";
function InputOTP({ className, containerClassName, ...props }) {
    return (_jsx(OTPInput, { "data-slot": "input-otp", containerClassName: cn("cn-input-otp flex items-center has-disabled:opacity-50", containerClassName), spellCheck: false, className: cn("cn-input-otp-input disabled:cursor-not-allowed", className), ...props }));
}
function InputOTPGroup({ className, ...props }) {
    return (_jsx("div", { "data-slot": "input-otp-group", className: cn("cn-input-otp-group flex items-center", className), ...props }));
}
function InputOTPSlot({ index, className, ...props }) {
    const inputOTPContext = React.useContext(OTPInputContext);
    const { char, hasFakeCaret, isActive } = inputOTPContext?.slots[index] ?? {};
    return (_jsxs("div", { "data-slot": "input-otp-slot", "data-active": isActive, className: cn("cn-input-otp-slot relative flex items-center justify-center data-[active=true]:z-10", className), ...props, children: [char, hasFakeCaret && (_jsx("div", { className: "cn-input-otp-caret pointer-events-none absolute inset-0 flex items-center justify-center", children: _jsx("div", { className: "cn-input-otp-caret-line" }) }))] }));
}
function InputOTPSeparator({ ...props }) {
    return (_jsx("div", { "data-slot": "input-otp-separator", className: "cn-input-otp-separator flex items-center", role: "separator", ...props, children: _jsx(IconPlaceholder, { lucide: "MinusIcon", tabler: "IconMinus", hugeicons: "MinusSignIcon", phosphor: "MinusIcon", remixicon: "RiSubtractLine" }) }));
}
export { InputOTP, InputOTPGroup, InputOTPSlot, InputOTPSeparator };
