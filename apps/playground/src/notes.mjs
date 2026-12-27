// Performance contacts never join the navigation pointer set. Release by
// owner even when focus moves, another note is held or a graph is pending.
export function momentary(button, press, release) {
  const held = new Set()
  function down(key) {
    if (held.has(key) || button.disabled) return
    held.add(key)
    press(key)
  }
  function up(key) {
    if (held.delete(key)) release(key)
  }
  button.addEventListener('pointerdown', e => {
    if (e.button) return
    e.preventDefault()
    button.setPointerCapture(e.pointerId)
    down(e.pointerId)
  })
  button.addEventListener('contextmenu', e => e.preventDefault())
  for (const event of ['pointerup', 'pointercancel', 'lostpointercapture']) {
    button.addEventListener(event, e => up(e.pointerId))
  }
  button.addEventListener('keydown', e => {
    if (![' ', 'Enter'].includes(e.key)) return
    e.preventDefault()
    if (!e.repeat) down(e.key)
  })
  window.addEventListener('keyup', e => up(e.key), true)
  window.addEventListener('blur', () => { for (const key of held) up(key) })
  return () => held.clear()
}

export function notes(session, error) {
  const owners = new Map()
  const buttons = [...document.querySelectorAll('[data-note]')]
  function press(key, note) {
    if (owners.has(key)) return
    let owner = 0
    while ([...owners.values()].includes(owner)) ++owner
    owners.set(key, owner)
    session.noteOn(owner, note).catch(reason => {
      if (owners.get(key) === owner) owners.delete(key)
      error(reason)
    })
  }
  function release(key) {
    const owner = owners.get(key)
    owners.delete(key)
    if (owner !== undefined) session.noteOff(owner).catch(error)
  }
  const reset = buttons.map(button => {
    const note = Number(button.dataset.note)
    return momentary(button, key => press(note + '/' + key, note), key => release(note + '/' + key))
  })
  function render({ audio, held }) {
    const playing = audio.phase === 'running' && !audio.muted
    if (!playing || !held.length) {
      owners.clear()
      for (const clear of reset) clear()
    }
    for (const button of buttons) {
      button.disabled = !playing
      button.ariaPressed = held.some(h => h.note === Number(button.dataset.note))
    }
  }
  return { render, press, release }
}
