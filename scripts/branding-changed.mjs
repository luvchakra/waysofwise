#!/usr/bin/env node
/**
 * Asked before scripts/site-changed.mjs (`ignoreCommand` in vercel.json): ends with 1 when the site must be built because the
 * branding saved in Admin -> Branding isn't on the live site yet, else with 0. Saving presses a deploy hook, which builds the
 * newest commit; right after a docs-only merge, site-changed.mjs alone would skip that build. No clear answer means a build.
 */
import { readFileSync } from "node:fs";
import { pathToFileURL } from "node:url";

const SITE = "https://waysofwise.com";

/** Why it has to be built, or nothing. */
export async function whyBuild(config, get = fetch) {
  const [url, key] = ["SUPABASE_URL", "SUPABASE_KEY"].map((k) => new RegExp(`^\\s*${k}: '([^']+)'`, "m").exec(config)?.[1]);
  const version = async (address, options) => {
    const res = await get(address, { cache: "no-store", signal: AbortSignal.timeout(10_000), ...options });
    const v = res.ok ? (await res.json())?.version : undefined;
    if (!Number.isInteger(v)) throw new Error(`${new URL(address).pathname} gave no version (${res.status})`);
    return v;
  };
  try {
    const [saved, live] = await Promise.all([
      version(`${url}/rest/v1/rpc/branding`, { method: "POST", headers: { apikey: key, "Content-Type": "application/json" }, body: "{}" }),
      version(`${SITE}/brand.json`),
    ]);
    return saved === live ? "" : `branding ${saved} is saved, the site shows ${live}`;
  } catch (e) {
    return `the branding could not be compared: ${e.message}`;
  }
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) {
  const why = await whyBuild(readFileSync(new URL("../config.js", import.meta.url), "utf8"));
  console.log(why ? `Build: ${why}` : "The live site has the saved branding.");
  process.exit(why ? 1 : 0);
}
