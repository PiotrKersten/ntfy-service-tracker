#!/usr/bin/env node
"use strict";
const LZ = require("lz-string");
let data = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => (data += chunk));
process.stdin.on("end", () => {
  const out = LZ.compressToEncodedURIComponent(data);
  process.stdout.write(out || "");
});
