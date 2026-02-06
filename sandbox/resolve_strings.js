
function getStringArray() {
  var stringArray = [
    "khEoj", "IZQra", "kcBUR", "log", "21280QqmUxj", "PqKND", "tIwHA", "tTuzz",
    "push", "reverse", "pop", "40254AstORu", "16271277rPeHwt", "MOEGp", "BGSOk",
    "NNNXI", "07jVbaQsoHi8G1zq", "axFne", "NaewF", "10BPuKfQ", "toByteArray", "search",
    "AfXHW", "return\x20(function)\x20", "hCdRV", "zOfzi", "zUCWk", "isPadding", "qcgol",
    "hZuxa", "SxSWc", "2730354VfvJRV", "xAHyB", "{}.constructor(\x22return\x22)(\x20)", "lwNTa",
    "ODBBT", "irkTf", "jYsVF", "console", "table", "charCodeAt", "fYWSu", "SaSUF",
    "fRCrn", "VUeiS", "63FJtNRX", "jZOcc", "vFDlr", "toString", "kSKrv", "mode",
    "DFYMn", "prototype", "apply", "concat", "133SleKnn", "length", "warn", "ERfWT",
    "constructor", "QBplA", "25yhYrjd", "tiSre", "FASbM", "AfQez", "aUJoE", "ctx\x20is\x20null!",
    "NGQaf", "input\x20is\x20null!", "QWFNZ", "pFkNq", "(((.+)+)+)+$", "UpDoy", "nQRQN",
    "ohEVR", "NHXQh", "kMJRV", "cWahB", "Guxwd", "fQihH", "qcNVZ", "hcypX", "bind",
    "uHdKs", "BaATo", "YSDyK", "MMFuy", "byteLength", "BCorI", "502420jLnIKW", "DKKEY",
    "itmUQ", "6486210XJbflz", "fromCharCode", "yBXdY", "saEJd", "CJaPK", "513168shquDm",
    "dCRaZ", "qIrif", "SpyMp", "GctFI",
  ];
  return stringArray;
}
function getString(index, dummy) {
  var arr = getStringArray();
  getString = function (idx, unused) {
    idx = idx - 0x6d;
    var val = arr[idx];
    return val;
  };
  return getString(index, dummy);
}

// Rotation logic
(function (getArr, targetValue) {
  var arr = getArr();
  while (!![]) {
    try {
      var calc =
        (parseInt(getString(0xba)) / 0x1) * (parseInt(getString(0xc9)) / 0x2) +
        parseInt(getString(0x6f)) / 0x3 +
        (parseInt(getString(0xa9)) / 0x4) * (parseInt(getString(0x8d)) / 0x5) +
        (-parseInt(getString(0xc1)) / 0x6) *
          (-parseInt(getString(0x87)) / 0x7) +
        (-parseInt(getString(0xb1)) / 0x8) * (parseInt(getString(0x7d)) / 0x9) +
        parseInt(getString(0xac)) / 0xa +
        -parseInt(getString(0xc2)) / 0xb;
      if (calc === targetValue) break;
      else arr["push"](arr["shift"]());
    } catch (e) {
      arr["push"](arr["shift"]());
    }
  }
})(getStringArray, 0x78376);

for (let i = 0x6d; i <= 0xd2; i++) {
    console.log(i.toString(16), getString(i));
}
