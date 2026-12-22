const VERSION = '38539aace7bde997';
const ASSETS = {
  "index.html": "12bff9f4a647bcfa4e351cb26b5d382a09f677026c12aa8b56fdfa699a0e2380",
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
  "media-map.js": "c0c53b1785f3ae7790b7f236b73270b9598de29792559078ac5b8880173537f3",
  "media/deadbug-loop.webp": "0461c47aa26030a342dd3784724b4f0d012bc1478342e64ffa411b135bac62c8",
  "media/deadbug.webp": "61a30910e424e9c1763c378025d967b46fbddca921881fdbff35280205c70546",
  "media/pressa-loop.webp": "777d0b2bed9bed2c5c10a09d2db46d2f8123487d9bea619874748260df918994",
  "media/pressa.webp": "169788066ab68962f51da7a2d2350166923b7684adc76a132b4943e8dcb1a6cb",
  "media/side.webp": "675e63cf6f5c35d2ddd68ea5ea49b21d8867f34a036e74d5e33ea27102d539e0"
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
