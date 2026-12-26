// Compile-only consumer. Keep production packages independent.
import { createAudioPort } from '../../web/session.mjs'
import { createSession, type Rack, type StoragePort } from '@tzdm/editor/session'
import { parameter, adjust, reduce } from '@tzdm/editor/commands'

export function attach(storage: StoragePort, history: readonly Rack[]) {
  const session = createSession({ audio: createAudioPort(), storage })
  const { active } = session.state
  if (active.version === 3) {
    session.camera('rack', active.layout.cameras.rack)
    const spec = parameter(active, 'source', 'hz')
    const edit = { type: 'set', id: 'source', key: 'hz', value: adjust(spec, 220, 0.01) } as const
    reduce(active, edit, history)
    return session.dispatch(edit)
  }
  return session.exportOriginal()
}
