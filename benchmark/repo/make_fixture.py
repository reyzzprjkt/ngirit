#!/usr/bin/env python3
"""Bikin repo fixture 'toko-mini' buat benchmark Ngirit di repo beneran.

Repo kecil tapi realistis: banyak file, katalog + changelog gede yang
gak relevan, beberapa file pengecoh (promo/shipping mirip-mirip).
Dua tugas, masing-masing dengan tes yang awalnya gagal:

  a  bugfix  total keranjang: diskon cuma buat subtotal (bukan ongkir),
             ongkir gratis kalau subtotal SETELAH diskon >= 200rb.
  b  fitur   filterKategori(produk, kategori): case-insensitive,
             'semua' = semua produk, ikuti pola cariProduk yang ada.

Pakai: python3 make_fixture.py <tujuan> <a|b>
"""
import json, sys
from pathlib import Path

FILES = {
"package.json": json.dumps({"name": "toko-mini", "private": True,
    "scripts": {"test": "node --test tests/*.test.js"}}, indent=2) + "\n",
"README.md": """# Toko Mini

Toko online kecil. `src/` logika, `data/` katalog, `tests/` tes (node --test).

Aturan total belanja:
- Diskon persen hanya untuk subtotal barang, BUKAN ongkir.
- Ongkir gratis kalau subtotal setelah diskon >= Rp200.000.
""",
"src/cart.js": """// Keranjang belanja.
function subtotal(items) {
  return items.reduce((s, i) => s + i.harga * i.qty, 0);
}

function hitungTotal(items, { diskonPersen = 0, ongkir = 0 } = {}) {
  const sub = subtotal(items);
  const ongkirAkhir = sub >= 200000 ? 0 : ongkir;
  return (sub + ongkirAkhir) * (1 - diskonPersen / 100);
}

module.exports = { subtotal, hitungTotal };
""",
"src/products.js": """// Daftar + pencarian produk.
const katalog = require('../data/catalog');

function daftarProduk() {
  return katalog;
}

function cariProduk(keyword) {
  const k = String(keyword).toLowerCase();
  return katalog.filter((p) => p.nama.toLowerCase().includes(k));
}

module.exports = { daftarProduk, cariProduk };
""",
"src/format.js": """function formatRupiah(n) {
  return 'Rp' + Math.round(n).toLocaleString('id-ID');
}
function formatTanggal(d) {
  return new Date(d).toLocaleDateString('id-ID');
}
module.exports = { formatRupiah, formatTanggal };
""",
"src/promo.js": """// Promo musiman. Bukan logika total keranjang.
function promoLebaran(total) {
  return total >= 500000 ? total * 0.9 : total;
}
function promoMember(total, tier) {
  const potong = { basic: 0.05, pro: 0.1, max: 0.15 }[tier] || 0;
  return total * (1 - potong);
}
module.exports = { promoLebaran, promoMember };
""",
"src/shipping.js": """// Ongkir per zona. Bukan logika total keranjang.
const ZONA = { jawa: 10000, sumatera: 20000, kalimantan: 30000, papua: 50000 };
function ongkirZona(zona, beratKg) {
  return (ZONA[zona] || 25000) * Math.ceil(beratKg);
}
module.exports = { ongkirZona };
""",
"src/stock.js": """function stokCukup(produk, qty) {
  return produk.stok >= qty;
}
function kurangiStok(produk, qty) {
  if (!stokCukup(produk, qty)) throw new Error('stok habis');
  produk.stok -= qty;
  return produk;
}
module.exports = { stokCukup, kurangiStok };
""",
"src/user.js": """function sapaUser(user) {
  return 'Halo, ' + (user?.nama || 'tamu');
}
function isMember(user) {
  return Boolean(user?.tier);
}
module.exports = { sapaUser, isMember };
""",
"docs/catatan.md": """# Catatan lama
- Promo lebaran 2025 sudah lewat, kodenya masih di src/promo.js.
- Ongkir zona belum termasuk asuransi.
- Katalog di data/catalog.js digenerate, jangan edit manual.
""",
}

TESTS = {
"a": """const { test } = require('node:test');
const assert = require('node:assert');
const { hitungTotal } = require('../src/cart');

test('diskon cuma subtotal, bukan ongkir', () => {
  // subtotal 100rb, diskon 10% -> 90rb, + ongkir 10rb = 100rb
  assert.strictEqual(
    hitungTotal([{ harga: 100000, qty: 1 }], { diskonPersen: 10, ongkir: 10000 }),
    100000);
});

test('ongkir gratis dinilai setelah diskon', () => {
  // subtotal 210rb, diskon 10% -> 189rb (<200rb) jadi ongkir tetap bayar
  assert.strictEqual(
    hitungTotal([{ harga: 210000, qty: 1 }], { diskonPersen: 10, ongkir: 10000 }),
    199000);
  // subtotal 250rb, diskon 10% -> 225rb (>=200rb) ongkir gratis
  assert.strictEqual(
    hitungTotal([{ harga: 250000, qty: 1 }], { diskonPersen: 10, ongkir: 10000 }),
    225000);
});

test('tanpa diskon tetap seperti semula', () => {
  assert.strictEqual(
    hitungTotal([{ harga: 50000, qty: 2 }], { ongkir: 10000 }), 110000);
});
""",
"b": """const { test } = require('node:test');
const assert = require('node:assert');
const { filterKategori, daftarProduk } = require('../src/products');

test('filter per kategori, case-insensitive', () => {
  const hasil = filterKategori(daftarProduk(), 'Elektronik');
  assert.ok(hasil.length > 0);
  assert.ok(hasil.every((p) => p.kategori.toLowerCase() === 'elektronik'));
});

test("'semua' mengembalikan semua produk", () => {
  assert.strictEqual(
    filterKategori(daftarProduk(), 'semua').length, daftarProduk().length);
});

test('kategori tidak ada = array kosong, input tidak berubah', () => {
  const semua = daftarProduk();
  assert.deepStrictEqual(filterKategori(semua, 'antariksa'), []);
  assert.strictEqual(semua.length, daftarProduk().length);
});
""",
}


def catalog():
    kategori = ["elektronik", "pakaian", "makanan", "rumah", "olahraga"]
    baris = ["// Katalog produk (digenerate, jangan edit manual).",
             "module.exports = ["]
    for i in range(1, 301):
        baris.append(
            f"  {{ id: {i}, nama: 'Produk {i}', kategori: '{kategori[i % 5]}', "
            f"harga: {10000 + i * 1000}, stok: {i % 50} }},")
    baris.append("];")
    return "\n".join(baris) + "\n"


def changelog():
    baris = ["# Changelog"]
    for v in range(60, 0, -1):
        baris += [f"\n## 1.{v}.0", f"- Perbaikan kecil rilis 1.{v}.",
                  "- Update katalog.", "- Rapikan tampilan daftar produk."]
    return "\n".join(baris) + "\n"


def main():
    tujuan, tugas = Path(sys.argv[1]), sys.argv[2]
    assert tugas in TESTS
    if tujuan.exists() and any(tujuan.iterdir()):
        sys.exit(f"tolak: {tujuan} tidak kosong (fixture menimpa file)")
    files = dict(FILES)
    files["data/catalog.js"] = catalog()
    files["CHANGELOG.md"] = changelog()
    files[f"tests/tugas-{tugas}.test.js"] = TESTS[tugas]
    for rel, isi in files.items():
        p = tujuan / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(isi)
    print(f"fixture tugas {tugas} -> {tujuan} ({len(files)} file)")


if __name__ == "__main__":
    main()
