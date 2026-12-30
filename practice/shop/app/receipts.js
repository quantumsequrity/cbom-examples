// Receipts of the Example Shop. Made up for practice: scan it, nobody has to run it.
const crypto = require('node:crypto');

// The key that signs the receipts.
function newReceiptKey() {
  return crypto.generateKeyPairSync('ec', { namedCurve: 'P-256' });
}

function signReceipt(privateKey, receipt) {
  return crypto.sign('sha256', Buffer.from(receipt), privateKey);
}

// The name under which a picture lies in the cache.
function cacheName(picture) {
  return crypto.createHash('sha1').update(picture).digest('hex');
}

// The checksum that a supplier asks for: the supplier says which one.
function checksum(file, method) {
  return crypto.createHash(method).update(file).digest('hex');
}

module.exports = { newReceiptKey, signReceipt, cacheName, checksum };
