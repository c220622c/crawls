
const fs = require('fs');
const path = require('path');

// Mock window
global.window = {};

// Load base64js (simple mock or require)
// Mu64.js had it.
global.base64js = {
    toByteArray: function(str) {
        return Buffer.from(str, 'base64');
    },
    fromByteArray: function(arr) {
        return Buffer.from(arr).toString('base64');
    }
};

// Read menuManger.js
const menuManagerPath = path.join(__dirname, '..', 'menuManger.js');
const menuManagerContent = fs.readFileSync(menuManagerPath, 'utf8');

// Eval menuManger.js to load MuData_KXC
eval(menuManagerContent);

// Now test decryption of a simple block
// But MuData_KXC expects base64 ciphertext.
// Let's create a test: Encrypt a block "00112233445566778899aabbccddeeff" (hex)
// Wait, MuData_KXC is decrypt only?
// It calls sm4Round.
// Let's inspect MuData_KXC source again.
// It calls sm4Round(ctx["sk"], inBlock, outBlock).
// And it seems to handle padding.

// Let's try to decrypt the FIRST 16 bytes of the file.
// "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"
// First 16 bytes (Base64): "fB0F1E1hhr8qgZMfL2KzjA==" (approx)

const testEncrypted = "fB0F1E1hhr8qgZMfL2KzjA=="; 
// 16 bytes of data.
// 7c 1d 05 d4 4d 61 86 bf 2a 81 93 1f 2f 62 b3 8c

const key = "1F3uPfGyhj3uSnfW";

try {
    const result = window.MuData_KXC(testEncrypted, key);
    console.log("Decrypted result (string):", result);
    // Print bytes if possible, but MuData_KXC returns string
    
    // We can verify if it runs at least.
} catch (e) {
    console.error("Error:", e);
}
