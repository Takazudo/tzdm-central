export type Input = string | Uint8Array
type Fixed = Readonly<Record<string, string | number | boolean>>
type Revisions = Readonly<{ faceRevision: number, registryRevision: number, planRevision: number }>
type Parameter = Readonly<{ min: number, max: number, integer?: boolean, values?: readonly number[] }>
type Slots = readonly (string | null)[]
export type Descriptor = Revisions & Readonly<{
  variant: Readonly<{ id: string, revision: number, model: string, modelRevision: number, units: 1 | 3, hp: number }>
  model: Readonly<{
    revision: number, dspRevision: number, fixed: Fixed, params: Readonly<Record<string, Parameter>>
    ports: Readonly<Record<string, Readonly<{ direction: 'in' | 'out' }>>>
  }>
  slots: Readonly<{ params: Slots, inputs: Slots, outputs: Slots }>
}>
type OldModule = Readonly<{
  id: string, model: string, revision: number, dspRevision: number, variant: string, variantRevision: number
  fixed: Fixed, params: Readonly<Record<string, number>>
}>
export type Module = OldModule & Revisions
export type Cable = Readonly<{ id: string, from: string, to: string }>
export type Group = Readonly<{ id: string, name: string, members: readonly string[] }>
export type Boundary = Readonly<{ socket: string, direction: 'in' | 'out', alias: string }>
type Point = Readonly<{ x: number, y: number }>
type Placement = Readonly<{ id: string, row: string, left: number, locked: boolean }>
type Position = Point & { readonly id: string }
type Camera = Readonly<{ panX: number, panY: number, zoom: number }>
type Layout = Readonly<{
  rack: Readonly<{
    rows: readonly Readonly<{ id: string, hp: number, u: 1 | 3 }>[]
    placements: readonly Placement[]
  }>
  diagram: Readonly<{ positions: readonly Position[] }>
}>
type Sound = Readonly<{ modules: readonly Module[], cables: readonly Cable[] }>
type Active = { readonly target: string }
type Target = Active | Readonly<{ target: null, orphan: string }>
type Legacy = Readonly<{ id: string, kind: 'device' | 'macro' }>
type Logical = Readonly<{
  lane: number, curve: 'linear' | 'exponential' | 'logarithmic', scale: number, polarity: 'unipolar' | 'bipolar'
}> & Readonly<
  | { channel: number, source: 'cc' | 'note', number: number, clock: 'ignore' }
  | { channel: number, source: 'pitch' | 'gate' | 'velocity', number: null, clock: 'ignore' }
  | { channel: null, source: 'clock' | 'transport', number: null, clock: 'follow' }
>
export type Midi = Logical & Target
export type Rack = Readonly<{
  format: 'tzdm.rack', version: 4
  sound: Sound & { readonly monitor: string | null }
  layout: Layout & { readonly cameras: Readonly<Record<'rack' | 'diagram', Camera>> }
  bindings: Readonly<{ legacy: readonly (Legacy & Target)[], macros: readonly (Target & { readonly slot: number })[] }>
  groups: readonly Group[], midi: readonly Midi[]
}>
export type Preset = Readonly<{
  format: 'tzdm.group-preset', version: 1, name: string, members: readonly string[], sound: Sound
  layout: Layout, boundaries: readonly Boundary[], midi?: readonly (Logical & Active)[]
}>
export type Document = Rack | Preset
export type LegacyRack = Readonly<{
  format: 'tzdm.rack', version: 1 | 2
  sound: Readonly<{ modules: readonly OldModule[], cables: readonly Omit<Cable, 'id'>[], monitor: string | null }>
  view?: Camera & { readonly positions: readonly Position[] }
  bindings?: readonly (Legacy & Active)[]
}>
export type RackV3 = Readonly<{
  format: 'tzdm.rack', version: 3
  sound: Readonly<{ modules: readonly OldModule[], cables: readonly Cable[], monitor: string | null }>
  layout: Rack['layout'], bindings: Rack['bindings']
}>
type Result<R extends RackV3 | Rack> = Readonly<{
  original: string, source: Readonly<
    | { format: 'tzdm.patch', version: 1 }
    | { format: 'tzdm.rack', version: 1 | 2 | 3 | R['version'] }
  >
}> & Readonly<
  | { mode: 'physical', rack: R }
  | { mode: 'legacy', rack: LegacyRack, conflicts: readonly Readonly<{
      from: string, destinations: readonly Omit<Cable, 'from'>[]
    }>[] }
>
export type Opened = Result<Rack>
export type Choices = { remove: string[], split: string[], hp: number }
type Budget = Readonly<{ before: number, after: number, limit: number }>
type Preview<T> = Readonly<{ report: Readonly<T>, confirm(): Rack }>
type GuestKey = 'tzdm.playground.v4' | 'tzdm.playground.v3' | 'tzdm.playground.v1'
export type Guest = Readonly<Record<GuestKey, string | null>>
export type Diagnostic = Readonly<{ code: DiagnosticCode, path: string, details: Record<string, unknown> }>
export type History = Readonly<{ past: readonly Rack[], present: Rack, future: readonly Rack[] }>
export interface Codec {
  historyStep(state: History, change: Rack | "undo" | "redo"): History
  validateRack(doc: unknown): Rack
  validatePreset(doc: unknown): Preset
  decode(input: Input): Document
  encode(doc: Document): Uint8Array
  save(doc: Document): string
  dryRun(input: Input): Opened
  exportOriginal(opened: Opened, candidate?: Rack | LegacyRack): string
  previewConversion(input: Input, choices: Choices): Preview<{
    removed: readonly Cable[], added: readonly OldModule[], placements: readonly Placement[], cables: readonly Cable[]
    budget: Readonly<Record<'modules' | 'cables' | 'hp', Budget>>, limitV: number | null
    timing: readonly Readonly<{ id: string, to: string, beforeSamples: number, afterSamples: number }>[]
    bindings: Readonly<{ preserved: number, disabled: number }>
  }>
  extract(rack: Rack, group: string, includeMidi?: boolean): Preset
  instantiate(rack: Rack, preset: Preset, options: Point & { left: number, includeMidi: boolean },
    history?: readonly Rack[]): Preview<{
      group: Group, placements: readonly Placement[], positions: readonly Position[]
      unlocked: readonly string[], boundaries: readonly Boundary[], mappings: number
    }>
  moveGroup(rack: Rack, group: string, delta: Point & { hp: number, rows: number }): Rack
  restoreGuest(values: Guest): Readonly<{ key: GuestKey, opened: Opened }> | null
  guestWrite(expected: Guest, observed: Guest, acknowledged: Rack, conversion?: Choices):
    Readonly<{ key: 'tzdm.playground.v4', value: string }> | null
}

export type DiagnosticCode =
  | 'SIZE' | 'UTF8' | 'JSON' | 'DEPTH' | 'MEMBER' | 'VERSION' | 'LEGACY' | 'SHAPE'
  | 'CAPACITY' | 'ID' | 'DUPLICATE' | 'TUPLE' | 'RANGE' | 'PORT' | 'DIRECTION'
  | 'OCCUPIED_OUT' | 'OCCUPIED_IN' | 'PLACEMENT' | 'OVERLAP' | 'LOCKED' | 'BINDING'
  | 'STALE' | 'CONVERSION' | 'LOSSY'
export const diagnostics: Readonly<Record<DiagnosticCode, string>>
export class PatchError extends TypeError implements Diagnostic {
  constructor(code: DiagnosticCode, path?: string, details?: Record<string, unknown>)
  readonly code: DiagnosticCode
  readonly path: string
  readonly details: Record<string, unknown>
}
export const limits: Readonly<{
  bytes: 262144, legacyBytes: 32768, v3Bytes: 131072, jsonDepth: 32
  modules: 32, cables: 64, bindings: 32, undo: 32, idLength: 48, coordinate: 16384
  minZoom: 0.125, maxZoom: 8, rows: 32, hp: 512, macros: 8, groups: 32, midi: 32
  boundaries: 64, label: 80
}>
export const guestKeys: readonly ['tzdm.playground.v4', 'tzdm.playground.v3', 'tzdm.playground.v1']
export const descriptors: readonly (Descriptor & { readonly code: number })[]
export function createCodec(entries?: readonly Descriptor[]): Codec
/** Frozen compatibility reader. Use createCodec().dryRun for rack v4. */
export function openPatch(input: Input): Result<RackV3>
