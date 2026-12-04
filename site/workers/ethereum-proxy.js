// 拟议草稿。默认不要部署。
// 用途：仅匹配 blog.mushroom.cv/ethereum 与 blog.mushroom.cv/ethereum/*，
// 反向代理到 https://ethereum-research-bot.pages.dev/ ，不改动博客其他路径。
//
// 拟议 route（必须两条都写，不要写成 /ethereum*，以免误伤其他路径）：
//   blog.mushroom.cv/ethereum
//   blog.mushroom.cv/ethereum/*
//
// 回滚：删除这两条 route（或删除本 Worker）。博客 /ethereum 会回到改前状态。

const UPSTREAM = "https://ethereum-research-bot.pages.dev";
const PREFIX = "/ethereum";

export default {
  async fetch(request) {
    const url = new URL(request.url);

    if (url.pathname === PREFIX) {
      const redirect = new URL(request.url);
      redirect.pathname = PREFIX + "/";
      return Response.redirect(redirect.toString(), 301);
    }

    if (url.pathname !== PREFIX && !url.pathname.startsWith(PREFIX + "/")) {
      return new Response("Not in proxy scope", { status: 404 });
    }

    const rest = url.pathname.slice(PREFIX.length) || "/";
    const target = new URL(rest + url.search, UPSTREAM);

    const headers = new Headers(request.headers);
    headers.set("Host", new URL(UPSTREAM).host);
    headers.delete("cf-connecting-ip");
    headers.delete("x-forwarded-host");

    const init = {
      method: request.method,
      headers,
      redirect: "manual",
    };
    if (request.method !== "GET" && request.method !== "HEAD") {
      init.body = request.body;
    }

    const upstream = await fetch(new Request(target.toString(), init));
    const outHeaders = new Headers(upstream.headers);
    const location = outHeaders.get("Location");
    if (location) {
      try {
        const loc = new URL(location, UPSTREAM);
        if (loc.hostname === new URL(UPSTREAM).hostname) {
          loc.protocol = url.protocol;
          loc.host = url.host;
          loc.pathname = PREFIX + (loc.pathname === "/" ? "/" : loc.pathname);
          outHeaders.set("Location", loc.toString());
        }
      } catch (err) {
        // keep original Location
      }
    }

    return new Response(upstream.body, {
      status: upstream.status,
      statusText: upstream.statusText,
      headers: outHeaders,
    });
  },
};
