const API_KEY = process.env.APPETIZE_API_KEY || "tok_n7275f75szlujtpl6e423bqdpi";
const BASE_URL = "https://api.appetize.io/v1/apps";

async function getAllApps(apiKey) {
  const apps = [];
  let nextKey = null;

  do {
    const url = new URL(BASE_URL);
    if (nextKey) {
      url.searchParams.set("nextKey", nextKey);
    }

    const res = await fetch(url, {
      method: "GET",
      headers: {
        "X-API-KEY": apiKey,
      },
    });

    if (!res.ok) {
      const text = await res.text();
      throw new Error(`HTTP ${res.status}: ${text}`);
    }

    const payload = await res.json();
    if (Array.isArray(payload.data)) {
      apps.push(...payload.data);
    }

    nextKey = payload.hasMore && payload.nextKey ? payload.nextKey : null;
  } while (nextKey);

  return apps;
}

getAllApps(API_KEY)
  .then((apps) => {
    console.log(`Total aplikasi: ${apps.length}`);
    for (const app of apps) {
      console.log(`- [${app.platform}] ${app.name} (${app.publicKey})`);
    }
  })
  .catch((err) => {
    console.error("Gagal mengambil data:", err.message);
    process.exit(1);
  });
