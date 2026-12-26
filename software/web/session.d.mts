// Structural port. No dependency on a renderer or editor package.
type Receipt = { generation: number, frame: number, sequence?: number, session?: number }
type Status = Readonly<{
  phase: 'stopped' | 'starting' | 'running' | 'error', muted: boolean, generation: number
  appliedFrame: number | null, sampleRate: number | null, error: string | null
}>
type Probes = {
  session: number, selection: number, generation: number, frame: number, frames: number
  serial: number, dropped: number, sampleRate: number
  readings: readonly {
    id: string, min: number, max: number, last: number, connected: boolean
    normal: 'zero' | 'a-in' | null, high: boolean | null
  }[]
}
export function createAudioPort(options?: { base?: string, sampleRate?: number }): {
  readonly state: Status
  open(initial: unknown): void
  apply(candidate: unknown, reset: boolean): Promise<void>
  subscribe(fn: (status: Status) => void): () => void
  onScope(fn: (data: { frame: number, raw: Float64Array, samples: Float32Array, peak: number }) => void): () => void
  onProbes(fn: (packet: Probes) => void): () => void
  selectProbes(ids: string[]): Promise<Required<Receipt>>
  beginAudition(id: string, key: string): {
    preview(value: number): Promise<(Required<Receipt> & { value: number }) | { superseded: true }>
    commit(value: number): Promise<unknown>
    cancel(): Promise<Receipt | undefined>
  }
  noteOn(owner: number, note: number, velocity?: number, offset?: number): Promise<Receipt>
  noteOff(owner: number, note: number, offset?: number): Promise<Receipt>
  cc1(value: number, offset?: number): Promise<Receipt>
  start(): Promise<void>
  panic(): Promise<Receipt | undefined>
  resume(): Promise<Receipt>
  stop(): void
  dispose(): void
}
