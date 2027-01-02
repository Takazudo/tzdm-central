// Explicit private build. Neither the site nor the existing host links it.
import { build, receivers } from './build.mjs'

export { receivers }

const exports = ['create', 'destroy', 'generation', 'wide_bytes', 'wide_buffer', 'validate_wide',
  'stage_wide_reset', 'stage_wide_remap', 'preview', 'cancel_preview', 'select_probes',
  'probe_buffer', 'probe_results', 'note_on', 'note_off', 'cc1', 'set', 'release', 'panic',
  'resume', 'render', 'volts', 'monitor'].map(name => 'tzdm_' + name)

export function buildWide(target, output, fixtures = false, extra = []) {
  if (!process.env.ZIG) throw new Error('Wide plans require Zig 0.14.1')
  build(target, output, ['-DTZDM_WIDE', ...(fixtures ? ['-DTZDM_WIDE_FIXTURES'] : []), ...extra], exports)
}
