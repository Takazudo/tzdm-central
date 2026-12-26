import type { Edit, Instance, PhysicalRack, Rack } from './session.mjs'

export type Parameter = Readonly<{
  label: string, unit: string, min: number, max: number, default: number, taper: 'linear' | 'log'
  centreClick: boolean, type: 'continuous'
}>
export type Part = Readonly<{
  ref: string, x: number, y: number, kind: string, enabled: boolean, state: string, address: string | null
  id?: string, group?: 'inputs' | 'outputs' | 'params', slot?: number, reason?: string, value?: string | number
  motion: Readonly<{ axis: string, hit: readonly number[], min?: readonly number[], max?: readonly number[] }>
}>
export function reduce(rack: PhysicalRack, command: Edit, history?: readonly Rack[]): PhysicalRack
export function panelParts(index: unknown, module: Instance): readonly Part[]
export function parameter(rack: Rack, id: string, key: string): Parameter
export function socket(rack: Rack, address: string): Readonly<{ direction: 'in' | 'out', kinds: readonly string[] }>
export function selectable(rack: Rack, id: string | null): boolean
export function adjust(spec: Parameter, value: number, delta: number, fine?: boolean): number
export function detent<T>(values: readonly T[], current: T, step?: 1 | -1): T
export function keepsNotes(before: PhysicalRack, after: PhysicalRack): boolean
