const VERSION = 'f8d95e3cb45010a9';
const ASSETS = {
  "index.html": "85e9f79c39160878f8585382c80bf17df09fe93483bf67ad8f39eb12b2501675",
  "archive.js": "d16538973e3dcfdfbae6875fa71c1c30a260c443d164bb87de6767f46a5312ef",
  "manifest.webmanifest": "b0ce75741f352ae42f24c965472acaaa1f6105d44773c7f7ebd1235e812901cf",
  "icon-192.png": "384710dcd7de3aa1f595223ab914c597d8559fde7fd217be4546512db937e0a9",
  "icon-512.png": "deac99ce6532880533bbd424b9abfbc7ac887cf0a0bdbe440831e41cde5a4cb5",
  "media/abductor.gif": "5d8ccca85b03ce3197cee1ae3edd0cc3d1ab10d319f0b33c0c9e5617cecd4167",
  "media/adductor.gif": "e001a89ef7c566bb66a6266516acb61afb1957e8ff84265a388740539c762a4a",
  "media/affondi.gif": "609e4f1fd3065c6a7275e2e11390ead2b879c4761445e93557236e746836beb8",
  "media/crunch.gif": "50cca78d6c9bbd88cb5151ea44e33ea8f245405190d8bcc68ade576844b4f453",
  "media/curlincline.gif": "7042e76a6c984d1ae82842e937ab0afab891968b59e6671a6f613f23d93fc7a8",
  "media/curlleg.gif": "fcb40aa46c5d3f392c46031bd51ab049f6cc1998a56db7a0ce3cff27408652d5",
  "media/curlstand.gif": "4e8455fbd6e9fa0f1f9d6e6ef5b00fec2019938a21cd8b702b40cce4a50e4d3e",
  "media/deadbug.gif": "9b3b5a5fbdb38849c39318f33ef8bdc8cd254a93ab2d28e1089c55001145e909",
  "media/french.gif": "fb3f10573c19091b858a9a8b16c84f23a853d990f955f098dc45bd61227e0d0c",
  "media/hip.gif": "c36b6ced2dacb81cd764105afa295ac5de72b5853040b65564f6b402c643ed1e",
  "media/hyper.gif": "b3a1f5f1496fba76047d81d96e3d85708695b03386389880347d60e4879a0c50",
  "media/lat.gif": "276f751e4f4a2630f4ac6c0a06ecef3b2581d4b5b3b0b94b51a59de0dfe5602e",
  "media/laterali.gif": "293a0e078d776a5ae036f3318856eb6a7489ad1a915cc15e64771f876c921693",
  "media/plank.gif": "bd5aaa514e505367aea30cb39f14e3e1d8de9e355bdc68570982ff9de2a88362",
  "media/pressa.gif": "24874e3b226c6b9a7d02b0243e90023f60d2b663c39034bd2e2045e8a78fb502",
  "media/pulley.gif": "e4fc7dfb154194e1cc667be162405f310924ca1f8b93761f0e9004e6ec3af8b9",
  "media/pushdown.gif": "d903e1ab48a2aa140219c71c4c872987b71e21fe3a792f416da362464e8b311f",
  "media/rdl.gif": "fa634424502164c42129c3b8e0009eade26d4ae2c2fe1d5ff3a51ccf33cdea58",
  "media/row.gif": "270260bbc06e5c4ca5eb5c6a5fe3536ecb4b58f7d03a17a83cc9324399099167",
  "media/shoulder.gif": "375ebf00027c1b59957f78caa0ccf34d291c838d86bbaf0c87321c188f073c0a",
  "media/side.gif": "e9de947aaa254be35f87af1b04996223803357318bc9b3cc8d24519aa7267969",
  "media/slanci.gif": "9dc137cfcbcf2ccd5697c7657e0cad613647a91e21718416a3b88ae8135283d0",
  "media/y.gif": "00738ffe54bd5a524bfa1c41bbf8817394b5f033fa834dac1e94bd783683d69a",
  "media-map.js": "97b1e1c94299624d7c13a7858ca0e91a564d9b946b0936fecb4217301d81dfc9",
  "media/abductor-loop.webp": "10ff0b2cd8c9023d5ba7423eb282b46c6c94df1cdf7cb75cfb56b54bab845feb",
  "media/abductor.webp": "1b3894b4c5b3c3a0a6ed576da0c7ceaca2820b38bc1929c0bd310facc5e7296e",
  "media/adductor-loop.webp": "be6aae9c0faff49d7c1a0dec33bbd87eccffc8df95bbac8e030cfdb04551680f",
  "media/adductor.webp": "6ea8afc3bdf7169d7981a18e33d0c11f255326ac07d8b473606a713f29d4e728",
  "media/affondi-loop.webp": "74089adbb6d1702a8ab25bf86f0932b31d2eb6921cbd21925626cf5a2caee55a",
  "media/affondi.webp": "ce84521841f7b932edb249c71e30c3c8c34070e065313ec17cac212502d0378a",
  "media/crunch-loop.webp": "7665399113caa24fc717ca1183c8486b8e1d83e133311d062ff9a49831b8a847",
  "media/crunch.webp": "d53f3f8e7d77e30fe41ad47e12f0b63404c716bcf5e7bc2263ad058c507df8be",
  "media/curlincline-loop.webp": "c99edb83c53ac24e374847d08a1029ee9813e92efb9933be23357e48c4575924",
  "media/curlincline.webp": "1dc9f61f2bf0c2cc6b5721606e2fa41f7d184162512ceb3cde0fba926aced2f7",
  "media/curlleg-loop.webp": "5da3e6b1e9e4be53b55dc5f26d6265a4a8253a317c0ebcc2cec22977fb83b9c4",
  "media/curlleg.webp": "95e5bb28def6c3cfb7d3a4b650fd8c77a3997432b02f1e33b241656319a9be74",
  "media/curlstand-loop.webp": "5a9bbc00f4ebd3ea8ff3205719a46afdbf0cf639100ac3c6151ae45445cd3ec2",
  "media/curlstand.webp": "1b3435f04396768084a19732e93bd3da63ebfafed8e051a4dca5a250bd493daa",
  "media/deadbug-loop.webp": "0461c47aa26030a342dd3784724b4f0d012bc1478342e64ffa411b135bac62c8",
  "media/deadbug.webp": "61a30910e424e9c1763c378025d967b46fbddca921881fdbff35280205c70546",
  "media/laterali-loop.webp": "c5e55c1346f418b2883a018bbdb05187bf42ff2dae58ed2446877ac426cf4792",
  "media/laterali.webp": "2ab4121a32175109bf2bbc09eba80f1612b5d6f2dc87b724f122e804ff81e90c",
  "media/plank.webp": "f947967d64fc6422732fe5551b741839e3ac4f80bfaa6981658f74e07fca365a",
  "media/pressa-loop.webp": "777d0b2bed9bed2c5c10a09d2db46d2f8123487d9bea619874748260df918994",
  "media/pressa.webp": "169788066ab68962f51da7a2d2350166923b7684adc76a132b4943e8dcb1a6cb",
  "media/pushdown-loop.webp": "1a1c07e645963cdc06d0bdc15a55a9029cc891f3641c17a7f14db35b74a5b388",
  "media/pushdown.webp": "8017ebe6439c2896f29e83550f099c1083a2eb5ae653894aed191b12541f31d7",
  "media/rdl-loop.webp": "d4ddafe8e9dc9b4a4ecdd9b6ca2f4a41b96b1d26f2782201bcc4b63c235cd7c9",
  "media/rdl.webp": "42cfe0e9781343389d18c0bf572cd597113a13833e2d781ff016054c724f1f98",
  "media/side.webp": "675e63cf6f5c35d2ddd68ea5ea49b21d8867f34a036e74d5e33ea27102d539e0",
  "media/y-loop.webp": "0a51a99f6364a0601d989c2e3bc7108d1874b2fc00a992c736c499de8c50918e",
  "media/y.webp": "86d5366d9e46d89563a2c86a879a189f7880e4b03380f349d80ed27854de987c",
  "variants/curlstand-uomo.webp": "c9c32ffd1d6894f0d1dc30bb47544371510092d54b345d1b0f731fdcca1a98ba",
  "variants/curlstand-uomo-loop.webp": "4644987c328b1d5f76a81ca5f56fb21acedc6252436686133fc9d8f5584dc452",
  "variants/curlstand-donna.webp": "593d00a9403fdbaebf33537de2bd60c2812b1fabfa937aaba11b36ee599ce3b3",
  "variants/curlstand-donna-loop.webp": "13ba76b4d372a77aec97a4b6e27cf5e2d008b59802ab318de145be7a4393b87b"
};
// Worker
const prefix = 'diario-meso:' + self.registration.scope + ':';
const cacheName = prefix + VERSION;
const paths = Object.keys(ASSETS);

self.addEventListener('install',event=>event.waitUntil((async()=>{
  const files = await Promise.all(paths.map(async path=>{
    const response = await fetch(path,{cache:'reload'});
    if (!response.ok || response.redirected) throw Error(path);
    const hash = await crypto.subtle.digest('SHA-256',await response.clone().arrayBuffer());
    if (Array.from(new Uint8Array(hash),x=>x.toString(16).padStart(2,'0')).join('') !== ASSETS[path])
      throw Error(path);
    return [path,response];
  }));
  const cache = await caches.open(cacheName);
  await Promise.all(files.map(([path,response])=>cache.put(path,response)));
  // Attendi la chiusura dei client della versione precedente.
})()));

self.addEventListener('activate',event=>event.waitUntil((async()=>{
  for (const name of await caches.keys()) {
    if ((name.startsWith(prefix) && name !== cacheName) ||
        (name === 'meso-diario-v3' && await caches.match(self.registration.scope,{cacheName:name})))
      await caches.delete(name);
  }
  await self.clients.claim();
})()));

self.addEventListener('message',event=>{
  if (event.data !== 'check') return;
  event.waitUntil((async()=>{
    const cache = await caches.open(cacheName);
    const present = await Promise.all(paths.map(path=>cache.match(path)));
    event.ports[0].postMessage(present.every(Boolean));
  })());
});

self.addEventListener('fetch',event=>{
  const request = event.request;
  if (request.method !== 'GET' || !request.url.startsWith(self.registration.scope)) return;
  const path = request.url.split('?')[0] === self.registration.scope ? 'index.html' : request;
  event.respondWith((async()=>{
    const cache = await caches.open(cacheName);
    return await cache.match(path,{ignoreSearch:true}) || fetch(request);
  })());
});
