import { getSessionCookie } from 'better-auth/cookies'
import { google } from 'better-auth/social-providers'

// Exercise the server libraries on fixed data only. Reading a cookie does
// not authenticate it. Never inspect the incoming request or enable a route.
export default {
  fetch() {
    const provider = google({ clientId: 'synthetic.invalid' })
    const fixture = new Headers({ cookie: '__Secure-better-auth.session_token=synthetic' })
    if (provider.id !== 'google' || getSessionCookie(fixture) !== 'synthetic' ||
        getSessionCookie(new Headers()) !== null) {
      throw new Error('Private runtime fixture failed')
    }
    return new Response(null, { status: 404, headers: { 'Cache-Control': 'no-store' } })
  }
}
