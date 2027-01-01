export type View = 'rack' | 'diagram'
export type Pointer = string | number
export type Camera = Readonly<{ panX: number, panY: number, zoom: number }>
export type PanelPosition = Readonly<{ row: string, left: number }>
export type NodePosition = Readonly<{ x: number, y: number }>
export type Placement = PanelPosition & NodePosition
export type Instance = Readonly<{
  id: string, model: string, revision: number, dspRevision: number, variant: string, variantRevision: number
  params: Readonly<Record<string, number>>, fixed: Readonly<Record<string, number | string>>
}>
export type Cable = Readonly<{ id: string, from: string, to: string }>
type Target = { readonly target: string } | { readonly target: null, readonly orphan: string }
type Opaque = Readonly<{ kind: 'device' | 'macro', id: string }>
type Sound<C> = Readonly<{ modules: readonly Instance[], cables: readonly C[], monitor: string | null }>
export type PhysicalRack = Readonly<{
  format: 'tzdm.rack', version: 3, sound: Sound<Cable>
  bindings: {
    readonly macros: readonly (Target & { readonly slot: number })[]
    readonly legacy: readonly (Target & Opaque)[]
  }
  layout: {
    readonly rack: {
      readonly rows: readonly Readonly<{ id: string, u: 1 | 3, hp: number }>[]
      readonly placements: readonly (PanelPosition & Readonly<{ id: string, locked: boolean }>)[]
    }
    readonly diagram: { readonly positions: readonly (NodePosition & { readonly id: string })[] }
    readonly cameras: Readonly<Record<View, Camera>>
  }
}>
export type LegacyRack = Readonly<{
  format: 'tzdm.rack', version: 1 | 2, sound: Sound<Omit<Cable, 'id'>>
  bindings?: readonly (Opaque & { readonly target: string })[]
  view?: Camera & { readonly positions: readonly (NodePosition & { readonly id: string })[] }
}>
export type Rack = PhysicalRack | LegacyRack
export type Input = string | Uint8Array
export type Edit =
  | { type: 'set', id: string, key: string, value: number }
  | { type: 'default', id: string, key: string }
  | { type: 'monitor', address: string | null }
  | { type: 'macro', slot: number, target: string | null }
  | { type: 'connect', start: string, end: string }
  | { type: 'movePlug', id: string, oldEnd: string, end: string }
  | { type: 'unplug', id: string, oldEnd: string }
  | { type: 'addRow', id: string, u: 1 | 3, hp: number }
  | ({ type: 'add', code: number } & Placement)
  | ({ type: 'duplicate', id: string } & Placement)
  | ({ type: 'move', id: string } & PanelPosition)
  | ({ type: 'position', id: string } & NodePosition)
  | { type: 'lock', id: string, locked: boolean }
  | { type: 'upgrade', id: string, revision: 2 }
  | { type: 'remove', id: string }
export type Command = Edit | { type: 'undo' | 'redo' } | { type: 'open', input: Input }
export type Intent = { kind: 'parameter', id: string, key: string }
  | { kind: 'plug', address: string } | { kind: 'move' | 'position', id: string }
export type Gesture = Readonly<Intent & { pointer: Pointer, serial: number, value?: number, cable?: string | null }>
export type Ticket = Readonly<{ serial: number, revision: number, expected: Rack }>
export type Drop = number | string | null | PanelPosition | NodePosition
export type Choices = { split: string[], remove: string[], hp: number }
type Budget = Readonly<{ before: number, after: number, limit: number }>
export type ConversionReport = Readonly<{
  added: readonly Instance[], removed: readonly Cable[], cables: readonly Cable[]
  placements: PhysicalRack['layout']['rack']['placements']
  budget: Readonly<Record<'modules' | 'cables' | 'hp', Budget>>
  timing: readonly Readonly<{ id: string, to: string, beforeSamples: number, afterSamples: number }>[]
  bindings: Readonly<{ preserved: number, disabled: number }>, limitV: number | null
}>

export type Transport = Readonly<{
  phase: 'starting' | 'stopped' | 'running' | 'error', muted: boolean, error: string | null
  sampleRate: number | null, generation: number, appliedFrame: number | null
}>
export type Receipt = Readonly<{ frame: number, generation: number, session?: number, sequence?: number }>
export type Preview = (Receipt & { readonly value: number }) | { readonly superseded: true }
export type Scope = Readonly<{ frame: number, raw: Float64Array, samples: Float32Array, peak: number }>
type ProbeWindow = Readonly<{
  session: number, selection: number, generation: number, frame: number, frames: number,
  serial: number, dropped: number, sampleRate: number
}>
type Reading = Readonly<{
  id: string, min: number, max: number, last: number, connected: boolean,
  normal: 'zero' | 'a-in' | null, high: boolean | null
}>
export type Packet = ProbeWindow & { readonly readings: readonly Reading[] }
export type Voltage = { status: 'unavailable' | 'stopped' } | (Reading & ProbeWindow & { status: 'live', ageMs: number })
type Unsubscribe = () => void
export interface AudioPort {
  readonly state: Transport
  open(initial: Rack): void
  apply(candidate: Rack, reset: boolean): Promise<void>
  subscribe(fn: (status: Transport) => void): Unsubscribe
  onProbes(fn: (packet: Packet) => void): Unsubscribe
  onScope(fn: (packet: Scope) => void): Unsubscribe
  selectProbes(ids: string[]): Promise<Required<Receipt>>
  beginAudition(id: string, key: string): {
    preview(value: number): Promise<Preview>
    commit(value: number): Promise<unknown>
    cancel(): Promise<Receipt | undefined>
  }
  noteOn(owner: number, note: number, velocity: number): Promise<Receipt>
  noteOff(owner: number, note: number): Promise<Receipt>
  cc1(value: number): Promise<Receipt>
  start(): Promise<void>
  panic(): Promise<Receipt | undefined>
  resume(): Promise<Receipt>
  stop(): void
  dispose(): void
}
export interface StoragePort {
  getItem(key: string): string | null
  setItem(key: string, value: string): void
}
export type Snapshot = Readonly<{
  revision: number, mode: 'physical' | 'legacy', active: Rack
  source: Readonly<{ format: 'tzdm.patch' | 'tzdm.rack', version: number }>
  conflicts: readonly Readonly<{ from: string, destinations: readonly Pick<Cable, 'id' | 'to'>[] }>[]
  view: View, selection: string | null, cablesLocked: boolean, gesture: Gesture | null
  pending: boolean, undoDepth: number, redoDepth: number, audio: Transport
  held: readonly Readonly<{ owner: number, note: number }>[]
  dirty: boolean, storageError: 'UNAVAILABLE' | 'PROTECTED' | 'CHANGED' | 'WRITE' | null
  recovery: Readonly<{ key: string, code: string | number }> | null
}>
export interface Session extends Pick<AudioPort, 'start' | 'stop' | 'panic' | 'resume' | 'cc1' | 'dispose' | 'onScope'> {
  readonly state: Snapshot
  subscribe(fn: (snapshot: Snapshot) => void): Unsubscribe
  capture(): Ticket
  dispatch(command: Command, ticket?: Ticket): Promise<Rack>
  conversion(choices: Choices): { report: ConversionReport, confirm(): Promise<PhysicalRack> }
  camera(view: View, position: Camera): void
  switchView(view: View): Promise<void>
  begin(intent: Intent, pointer: Pointer): Ticket
  preview(ticket: Ticket, pointer: Pointer, value: Drop): Promise<PhysicalRack | Preview | undefined>
  drop(ticket: Ticket, pointer: Pointer, value: Drop): Promise<PhysicalRack>
  cancel(ticket: Ticket, pointer: Pointer): Promise<Receipt | undefined>
  select(id: string | null): void
  lockCables(locked: boolean): Promise<void>
  exportText(): string
  exportOriginal(): string
  save(): void
  observe(ids: string[]): Promise<Required<Receipt>>
  voltage(id: string): Voltage
  noteOn(owner: number, note: number, velocity?: number): Promise<Receipt | undefined>
  noteOff(owner: number): Promise<Receipt | undefined>
}
export const storageKey: 'tzdm.playground.v3'
export function createSession(options: {
  audio: AudioPort, storage?: StoragePort, initial?: Input, now?: () => number, onError?: (error: unknown) => void
}): Session
