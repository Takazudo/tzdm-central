// Keep the strip mounted across panel redraws. An edit can finish between
// pointerdown and pointerup. Each physical press has its own engine owner.
export function noteStrip(audio, strip, button, signal, say) {
  const held = new Map()
  const keys = [60, 72].map(note => {
    const key = button('Note ' + note, null)
    key.setAttribute('aria-pressed', 'false')
    key.title = 'Hold with a pointer, Space or Enter'
    key.onpointerdown = e => {
      if (e.button) return
      key.setPointerCapture(e.pointerId)
      press(e.pointerId, key, note)
    }
    for (const type of ['pointerup', 'pointercancel', 'lostpointercapture'])
      key.addEventListener(type, e => release(e.pointerId))
    key.oncontextmenu = e => e.preventDefault()
    key.onkeydown = e => {
      if (e.key !== ' ' && e.key !== 'Enter') return
      e.preventDefault()
      if (!e.repeat) press(e.code || e.key, key, note)
    }
    return key
  })
  // Focus may move to a control or to another note during a hold.
  window.addEventListener('keyup', e => release(e.code || e.key), { signal, capture: true })

  function press(id, key, note) {
    if (held.has(id)) return
    if (audio.state.pending) return say('Wait for the edit to finish, then play again.')
    let owner = 0
    const used = new Set([...held.values()].map(item => item.owner))
    while (used.has(owner)) owner++
    if (owner >= 16) return say('Release a note first.')
    const entry = { key, owner, note }
    held.set(id, entry)
    key.setAttribute('aria-pressed', 'true')
    audio.noteOn(owner, note).catch(error => {
      if (held.get(id) === entry) {
        forget(id)
        say(error.message)
      }
    })
  }
  function forget(id) {
    const { key } = held.get(id)
    held.delete(id)
    if (![...held.values()].some(item => item.key === key)) key.setAttribute('aria-pressed', 'false')
  }
  function release(id) {
    const entry = held.get(id)
    if (!entry) return
    forget(id)
    // Key-up always uses the host's reserved path, even during a graph swap.
    audio.noteOff(entry.owner, entry.note).catch(error => {
      if (error.name !== 'AbortError') say(error.message)
    })
  }
  function clear() {
    held.clear()
    for (const key of keys) key.setAttribute('aria-pressed', 'false')
  }
  const panic = button('Panic', () => {
    const action = audio.state.muted ? audio.resume : audio.panic
    action().catch(error => {
      if (error.name !== 'AbortError') say(error.message)
    })
  })
  strip.append(...keys, panic)
  function update(state) {
    strip.hidden = state.active.version !== 2
    const off = state.phase !== 'running'
    if (off || state.muted || strip.hidden) clear()
    for (const key of keys) key.disabled = off || state.muted
    panic.disabled = off
    panic.textContent = state.muted ? 'Resume' : 'Panic'
  }
  return { update, clear }
}
