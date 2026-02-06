
const val = 0x80000000;
console.log("0x80000000 >> 31 =", val >> 31);
console.log("0x80000000 >>> 31 =", val >>> 31);
const rotl = (val, n) => (val << n) | (val >> (32 - n));
console.log("rotl(0x80000000, 1) =", rotl(0x80000000, 1));
