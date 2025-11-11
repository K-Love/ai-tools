// Mobidea Geo/Device-Aware Edge Redirector
// Deploy to Cloudflare Workers (Free tier: 100k requests/day)

const MOBIDEA_SMARTLINK = 'https://www.posicaodominate.wiki/?sl=6025623-329f0&pub_click_id={clickid}&site={subID}&pub_sub_id={sub_subID}'; // Replace with your actual smartlink

addEventListener('fetch', event => {
  event.respondWith(handleRequest(event.request))
})

async function handleRequest(request) {
  const url = new URL(request.url);
  const userAgent = request.headers.get('user-agent') || '';
  const country = request.headers.get('cf-ipcountry') || 'US';

  // Extract tool name from path
  const toolName = url.pathname.replace('/', '').replace('.html', '') || 'ai-tools';

  // Device detection
  const isMobile = /Mobile|Android|iPhone/i.test(userAgent);
  const deviceType = isMobile ? 'mobile' : 'desktop';

  // Build tracking URL with subIDs
  const trackingUrl = `${MOBIDEA_SMARTLINK}?sub1=${toolName}&sub2=${country}&sub3=${deviceType}&sub4=${Date.now()}`;

  // Log for analytics (optional)
  console.log(`Redirect: ${toolName} | ${country} | ${deviceType}`);

  // 302 redirect to Mobidea
  return Response.redirect(trackingUrl, 302);
}
