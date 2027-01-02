// Explanatory panel data only. Runtime port bindings come from the pinned editor manifest.
export const models = {
  "OSC": {
    "schemaVersion": 1,
    "id": "tzdm-osc",
    "name": {
      "en": "Oscillator",
      "ja": "オシレーター"
    },
    "description": {
      "en": "Pitch sets the frequency of four simultaneous waveforms. Patch TRI for a softer starting point or SAW for more upper harmonics.",
      "ja": "サイン波、三角波、ノコギリ波、パルス波を同時に出力。1V/OCT で音程を変えます。"
    },
    "panels": [
      {
        "id": "studio-osc",
        "family": "Studio",
        "hp": 15,
        "u": 3,
        "ports": [
          "J1",
          "J5",
          "J6",
          "J7",
          "J8"
        ],
        "controls": [
          "RV1",
          "SW1",
          "RV2",
          "RV4"
        ],
        "points": [
          {
            "id": "studio-osc/J1",
            "ref": "J1",
            "x": 12.44,
            "y": 86.857,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "1V/OCT"
            },
            "body": {
              "en": "An increase of one volt raises pitch by an octave.",
              "ja": "1V 上がるごとに音程が1オクターブ上がります。"
            }
          },
          {
            "id": "studio-osc/RV1",
            "ref": "RV1",
            "x": 71.77,
            "y": 45.429,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Tune"
            },
            "body": {
              "en": "Tune the oscillator in octaves around the base pitch.",
              "ja": "基準ピッチを中心に音程を変えます。"
            }
          },
          {
            "id": "studio-osc/RV4",
            "ref": "RV4",
            "x": 71.77,
            "y": 66.571,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Width"
            },
            "body": {
              "en": "Changes the duty cycle of the pulse output.",
              "ja": "パルス波のデューティ比を変えます。"
            }
          },
          {
            "id": "studio-osc/J7",
            "ref": "J7",
            "x": 68.421,
            "y": 86.857,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "SAW"
            },
            "body": {
              "en": "A bright sawtooth source for filtering.",
              "ja": "倍音の多いノコギリ波です。"
            }
          }
        ]
      },
      {
        "id": "tzdm-osc-3u",
        "family": "TZDM",
        "u": 3,
        "hp": 8,
        "ports": [
          "J1",
          "J5",
          "J6",
          "J7",
          "J8"
        ],
        "controls": [
          "RV1",
          "SW1",
          "RV2",
          "RV4"
        ],
        "layout": {
          "id": "tzdm-osc-3u",
          "module": "tzdm-osc",
          "units": 3,
          "hp": 8,
          "w": 40.3,
          "h": 128.5,
          "screws": [
            [
              34.255,
              3
            ],
            [
              6.045,
              125.5
            ]
          ],
          "parts": [
            {
              "ref": "SW1",
              "kind": "octave",
              "name": "OCT",
              "x": 11.5,
              "y": 22,
              "bore": 10,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "RV1",
              "kind": "knob",
              "name": "TUNE",
              "x": 31.75,
              "y": 22,
              "bore": 6.8,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "RV2",
              "kind": "trimmer",
              "name": "FINE",
              "x": 7.75,
              "y": 47,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "SW2",
              "kind": "toggle",
              "name": "RANGE",
              "x": 20.15,
              "y": 48.4,
              "bore": 5.8,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "RV3",
              "kind": "trimmer",
              "name": "FM",
              "x": 32.55,
              "y": 47,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "RV4",
              "kind": "trimmer",
              "name": "PW",
              "x": 7.75,
              "y": 67,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "SW3",
              "kind": "toggle",
              "name": "SYNC",
              "x": 20.15,
              "y": 68.4,
              "bore": 5.8,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "RV5",
              "kind": "trimmer",
              "name": "PWM",
              "x": 32.55,
              "y": 67,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "J1",
              "kind": "in",
              "name": "1V/OCT",
              "x": 5,
              "y": 97.4,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J2",
              "kind": "in",
              "name": "FM",
              "x": 15.1,
              "y": 97.4,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J3",
              "kind": "in",
              "name": "PWM",
              "x": 25.2,
              "y": 97.4,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J4",
              "kind": "in",
              "name": "SYNC",
              "x": 35.3,
              "y": 97.4,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J5",
              "kind": "out",
              "name": "SIN",
              "x": 5,
              "y": 112.2,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J6",
              "kind": "out",
              "name": "TRI",
              "x": 15.1,
              "y": 112.2,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J7",
              "kind": "out",
              "name": "SAW",
              "x": 25.2,
              "y": 112.2,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J8",
              "kind": "out",
              "name": "PUL",
              "x": 35.3,
              "y": 112.2,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            }
          ]
        },
        "points": [
          {
            "id": "tzdm-osc-3u/J1",
            "ref": "J1",
            "x": 12.407,
            "y": 75.798,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "1V/OCT"
            },
            "body": {
              "en": "An increase of one volt raises pitch by an octave.",
              "ja": "1V 上がるごとに音程が1オクターブ上がります。"
            }
          },
          {
            "id": "tzdm-osc-3u/RV1",
            "ref": "RV1",
            "x": 78.784,
            "y": 17.121,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Tune"
            },
            "body": {
              "en": "Tune the oscillator in octaves around the base pitch.",
              "ja": "基準ピッチを中心に音程を変えます。"
            }
          },
          {
            "id": "tzdm-osc-3u/RV4",
            "ref": "RV4",
            "x": 19.231,
            "y": 52.14,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Width"
            },
            "body": {
              "en": "Changes the duty cycle of the pulse output.",
              "ja": "パルス波のデューティ比を変えます。"
            }
          },
          {
            "id": "tzdm-osc-3u/J7",
            "ref": "J7",
            "x": 62.531,
            "y": 87.315,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "SAW"
            },
            "body": {
              "en": "A bright sawtooth source for filtering.",
              "ja": "倍音の多いノコギリ波です。"
            }
          }
        ]
      }
    ],
    "markdown": {
      "en": "## Oscillator\nPitch sets the frequency of four simultaneous waveforms. Patch TRI for a softer starting point or SAW for more upper harmonics.\n\n### Patch tip\nSet the coarse pitch first. Fine shifts it by cents.",
      "ja": "## オシレーター\nサイン波、三角波、ノコギリ波、パルス波を同時に出力。1V/OCT で音程を変えます。\n\n### パッチのヒント\nまずオクターブを決め、Fine で微調整します。"
    },
    "baseProperties": {
      "id": "instance ID within rack",
      "type": "module definition ID",
      "t": "model code",
      "panelId": "panel ID",
      "row": "row index",
      "hp": "left edge in HP",
      "alias": "display name",
      "color": "label color",
      "locked": "position lock",
      "muted": "mute",
      "p": "physical parameters by reference",
      "markdown": "localized notes",
      "properties": "user fields with own ID"
    },
    "extensions": [
      {
        "id": "tzdm.osc.transpose",
        "bind": "transpose",
        "label": {
          "en": "Transpose",
          "ja": "移調"
        },
        "default": 0,
        "type": "number",
        "min": -24,
        "max": 24,
        "step": 1,
        "unit": "st"
      },
      {
        "id": "audio.trim",
        "bind": "trim",
        "type": "number",
        "label": {
          "en": "Output trim",
          "ja": "出力補正"
        },
        "min": 0,
        "max": 1.5,
        "step": 0.01,
        "default": 1
      },
      {
        "id": "audio.invert",
        "bind": "invert",
        "type": "boolean",
        "label": {
          "en": "Invert polarity",
          "ja": "極性を反転"
        },
        "default": false
      }
    ],
    "routing": {
      "nodes": [
        {
          "id": "J1",
          "label": {
            "en": "1V/OCT"
          },
          "refs": [
            "J1"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "SW1",
          "label": {
            "en": "Octave",
            "ja": "オクターブ"
          },
          "refs": [
            "SW1"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "pitch",
          "label": {
            "en": "Tune / Fine",
            "ja": "粗調 / 微調"
          },
          "refs": [
            "RV1",
            "RV2"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "convert",
          "label": {
            "en": "Pitch → frequency",
            "ja": "音程 → 周波数"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "phase",
          "label": {
            "en": "Phase accumulator",
            "ja": "位相の積算"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "RV4",
          "label": {
            "en": "Pulse width",
            "ja": "パルス幅"
          },
          "refs": [
            "RV4"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "wave0",
          "label": {
            "en": "Sine",
            "ja": "正弦波"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "wave1",
          "label": {
            "en": "Triangle",
            "ja": "三角波"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "wave2",
          "label": {
            "en": "Saw",
            "ja": "ノコギリ"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "wave3",
          "label": {
            "en": "Pulse",
            "ja": "パルス"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "J5",
          "label": {
            "en": "SIN"
          },
          "refs": [
            "J5"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J6",
          "label": {
            "en": "TRI"
          },
          "refs": [
            "J6"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J7",
          "label": {
            "en": "SAW"
          },
          "refs": [
            "J7"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J8",
          "label": {
            "en": "PUL"
          },
          "refs": [
            "J8"
          ],
          "role": "out",
          "color": "#54d9ba"
        }
      ],
      "edges": [
        [
          "convert",
          "phase"
        ],
        [
          "phase",
          "wave0"
        ],
        [
          "phase",
          "wave1"
        ],
        [
          "phase",
          "wave2"
        ],
        [
          "phase",
          "wave3"
        ],
        [
          "RV4",
          "wave3"
        ],
        [
          "J1",
          "convert"
        ],
        [
          "SW1",
          "convert"
        ],
        [
          "pitch",
          "convert"
        ],
        [
          "wave0",
          "J5"
        ],
        [
          "wave1",
          "J6"
        ],
        [
          "wave2",
          "J7"
        ],
        [
          "wave3",
          "J8"
        ]
      ],
      "description": {
        "en": "Set the coarse pitch first. Fine shifts it by cents.",
        "ja": "まずオクターブを決め、Fine で微調整します。"
      }
    },
    "ports": [
      {
        "ref": "J1",
        "dir": "in",
        "label": {
          "en": "1V/OCT"
        }
      },
      {
        "ref": "J5",
        "dir": "out",
        "label": {
          "en": "SIN"
        }
      },
      {
        "ref": "J6",
        "dir": "out",
        "label": {
          "en": "TRI"
        }
      },
      {
        "ref": "J7",
        "dir": "out",
        "label": {
          "en": "SAW"
        }
      },
      {
        "ref": "J8",
        "dir": "out",
        "label": {
          "en": "PUL"
        }
      }
    ]
  },
  "AR": {
    "schemaVersion": 1,
    "id": "tzdm-ar",
    "name": {
      "en": "Envelope",
      "ja": "エンベロープ"
    },
    "description": {
      "en": "An envelope rises and falls at two adjustable rates. Loop mode also makes a repeating control signal.",
      "ja": "立ち上がりと減衰の時間を設定。ループさせると周期的な変調にも使えます。"
    },
    "panels": [
      {
        "id": "studio-ar",
        "family": "Studio",
        "hp": 13,
        "u": 3,
        "ports": [
          "J1",
          "J6",
          "J7"
        ],
        "controls": [
          "RV1",
          "RV2",
          "SW1"
        ],
        "points": [
          {
            "id": "studio-ar/RV1",
            "ref": "RV1",
            "x": 26.744,
            "y": 47.429,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Rise"
            },
            "body": {
              "en": "Time to travel from silence to peak.",
              "ja": "ゼロからピークまでの時間です。"
            }
          },
          {
            "id": "studio-ar/RV2",
            "ref": "RV2",
            "x": 73.256,
            "y": 47.429,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Fall"
            },
            "body": {
              "en": "Time to return to zero.",
              "ja": "ピークからゼロに戻る時間です。"
            }
          },
          {
            "id": "studio-ar/SW1",
            "ref": "SW1",
            "x": 50,
            "y": 72.571,
            "category": "mode",
            "color": "#b49bff",
            "label": {
              "en": "Mode"
            },
            "body": {
              "en": "Loop repeats. ASR follows the gate.",
              "ja": "Loop は反復、ASR はゲートに追従します。"
            }
          },
          {
            "id": "studio-ar/J6",
            "ref": "J6",
            "x": 50,
            "y": 86.857,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "ENV"
            },
            "body": {
              "en": "Patch this unipolar envelope into FOLD CV or FREQ CV. Rise and Fall shape the voltage.",
              "ja": "上昇と下降で作った正の電圧です。FOLD CV や FREQ CV に接続できます。"
            }
          }
        ]
      },
      {
        "id": "tzdm-ar-3u",
        "family": "TZDM",
        "u": 3,
        "hp": 6,
        "ports": [
          "J1",
          "J6",
          "J7"
        ],
        "controls": [
          "RV1",
          "RV2",
          "SW1"
        ],
        "layout": {
          "id": "tzdm-ar-3u",
          "module": "tzdm-ar",
          "units": 3,
          "hp": 6,
          "w": 30,
          "h": 128.5,
          "screws": [
            [
              23.955,
              3
            ],
            [
              6.045,
              125.5
            ]
          ],
          "parts": [
            {
              "ref": "RV1",
              "kind": "slider",
              "name": "RISE",
              "x": 6.6,
              "y": 32.15,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": [
                3,
                38,
                1.5
              ]
            },
            {
              "ref": "RV2",
              "kind": "slider",
              "name": "FALL",
              "x": 23.4,
              "y": 32.15,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": [
                3,
                38,
                1.5
              ]
            },
            {
              "ref": "SW1",
              "kind": "toggle",
              "name": "MODE",
              "x": 15,
              "y": 17.6,
              "bore": 5.8,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "SW2",
              "kind": "toggle",
              "name": "SHAPE",
              "x": 15,
              "y": 32.7,
              "bore": 5.8,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "SW3",
              "kind": "toggle",
              "name": "STAGE",
              "x": 15,
              "y": 47.8,
              "bore": 5.8,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "SW4",
              "kind": "button",
              "name": "TRIG",
              "x": 23.4,
              "y": 62.4,
              "bore": 4.3,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J1",
              "kind": "in",
              "name": "SIG",
              "x": 6.6,
              "y": 62.4,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J2",
              "kind": "in",
              "name": "RISE CV",
              "x": 6.6,
              "y": 76.08,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J3",
              "kind": "in",
              "name": "FALL CV",
              "x": 23.4,
              "y": 76.08,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J4",
              "kind": "out",
              "name": "EOC",
              "x": 6.6,
              "y": 89.76,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J5",
              "kind": "out",
              "name": "STG",
              "x": 23.4,
              "y": 89.76,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J6",
              "kind": "out",
              "name": "ENV",
              "x": 6.6,
              "y": 103.44,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J7",
              "kind": "out",
              "name": "BIP",
              "x": 23.4,
              "y": 103.44,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            }
          ]
        },
        "points": [
          {
            "id": "tzdm-ar-3u/RV1",
            "ref": "RV1",
            "x": 22,
            "y": 25.019,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Rise"
            },
            "body": {
              "en": "Time to travel from silence to peak.",
              "ja": "ゼロからピークまでの時間です。"
            }
          },
          {
            "id": "tzdm-ar-3u/RV2",
            "ref": "RV2",
            "x": 78,
            "y": 25.019,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Fall"
            },
            "body": {
              "en": "Time to return to zero.",
              "ja": "ピークからゼロに戻る時間です。"
            }
          },
          {
            "id": "tzdm-ar-3u/SW1",
            "ref": "SW1",
            "x": 50,
            "y": 13.696,
            "category": "mode",
            "color": "#b49bff",
            "label": {
              "en": "Mode"
            },
            "body": {
              "en": "Loop repeats. ASR follows the gate.",
              "ja": "Loop は反復、ASR はゲートに追従します。"
            }
          },
          {
            "id": "tzdm-ar-3u/J6",
            "ref": "J6",
            "x": 22,
            "y": 80.498,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "ENV"
            },
            "body": {
              "en": "Patch this unipolar envelope into FOLD CV or FREQ CV. Rise and Fall shape the voltage.",
              "ja": "上昇と下降で作った正の電圧です。FOLD CV や FREQ CV に接続できます。"
            }
          }
        ]
      }
    ],
    "markdown": {
      "en": "## Envelope\nAn envelope rises and falls at two adjustable rates. Loop mode also makes a repeating control signal.\n\n### Patch tip\nSwitch LOOP to ASR to follow a gate at SIG.",
      "ja": "## エンベロープ\n立ち上がりと減衰の時間を設定。ループさせると周期的な変調にも使えます。\n\n### パッチのヒント\nLOOP を ASR に切り替えると SIG のゲートに追従します。"
    },
    "baseProperties": {
      "id": "instance ID within rack",
      "type": "module definition ID",
      "t": "model code",
      "panelId": "panel ID",
      "row": "row index",
      "hp": "left edge in HP",
      "alias": "display name",
      "color": "label color",
      "locked": "position lock",
      "muted": "mute",
      "p": "physical parameters by reference",
      "markdown": "localized notes",
      "properties": "user fields with own ID"
    },
    "extensions": [
      {
        "id": "tzdm.ar.timeScale",
        "bind": "timeScale",
        "label": {
          "en": "Time scale",
          "ja": "時間倍率"
        },
        "default": 1,
        "type": "number",
        "min": 0.25,
        "max": 4,
        "step": 0.25,
        "unit": "×"
      },
      {
        "id": "audio.trim",
        "bind": "trim",
        "type": "number",
        "label": {
          "en": "Output trim",
          "ja": "出力補正"
        },
        "min": 0,
        "max": 1.5,
        "step": 0.01,
        "default": 1
      },
      {
        "id": "audio.invert",
        "bind": "invert",
        "type": "boolean",
        "label": {
          "en": "Invert polarity",
          "ja": "極性を反転"
        },
        "default": false
      }
    ],
    "routing": {
      "nodes": [
        {
          "id": "J1",
          "label": {
            "en": "SIG"
          },
          "refs": [
            "J1"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "SW1",
          "label": {
            "en": "Loop / ASR",
            "ja": "ループ / ASR"
          },
          "refs": [
            "SW1"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "mode",
          "label": {
            "en": "Trigger logic",
            "ja": "トリガー判定"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "RV1",
          "label": {
            "en": "Rise",
            "ja": "上昇"
          },
          "refs": [
            "RV1"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "RV2",
          "label": {
            "en": "Fall",
            "ja": "下降"
          },
          "refs": [
            "RV2"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "env",
          "label": {
            "en": "Envelope",
            "ja": "包絡線"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "J6",
          "label": {
            "en": "ENV"
          },
          "refs": [
            "J6"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J7",
          "label": {
            "en": "BIP"
          },
          "refs": [
            "J7"
          ],
          "role": "out",
          "color": "#54d9ba"
        }
      ],
      "edges": [
        [
          "J1",
          "mode"
        ],
        [
          "SW1",
          "mode"
        ],
        [
          "mode",
          "RV1"
        ],
        [
          "mode",
          "RV2"
        ],
        [
          "RV1",
          "env"
        ],
        [
          "RV2",
          "env"
        ],
        [
          "env",
          "J6"
        ],
        [
          "env",
          "J7"
        ]
      ],
      "description": {
        "en": "Switch LOOP to ASR to follow a gate at SIG.",
        "ja": "LOOP を ASR に切り替えると SIG のゲートに追従します。"
      }
    },
    "ports": [
      {
        "ref": "J1",
        "dir": "in",
        "label": {
          "en": "SIG"
        }
      },
      {
        "ref": "J6",
        "dir": "out",
        "label": {
          "en": "ENV"
        }
      },
      {
        "ref": "J7",
        "dir": "out",
        "label": {
          "en": "BIP"
        }
      }
    ]
  },
  "B-MULT": {
    "schemaVersion": 1,
    "id": "tzdm-b-mult",
    "name": {
      "en": "Buffered Multiple",
      "ja": "バッファード・マルチプル"
    },
    "description": {
      "en": "A buffered splitter sends one control voltage to several destinations. The 3U version also has an independent B bank.",
      "ja": "電圧を複数の行き先に分配。B に入力がないときは A の信号を引き継ぎます。"
    },
    "panels": [
      {
        "id": "studio-b-mult",
        "family": "Studio",
        "hp": 8,
        "u": 3,
        "ports": [
          "J1",
          "J5",
          "J2",
          "J3",
          "J4",
          "J6",
          "J7",
          "J8"
        ],
        "controls": [],
        "points": [
          {
            "id": "studio-b-mult/J1",
            "ref": "J1",
            "x": 27.778,
            "y": 24.571,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "IN A"
            },
            "body": {
              "en": "The source shared by the buffered outputs.",
              "ja": "複数の出力に送る信号をつなぎます。"
            }
          },
          {
            "id": "studio-b-mult/J2",
            "ref": "J2",
            "x": 27.778,
            "y": 45.143,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "A1"
            },
            "body": {
              "en": "A1 carries a buffered copy of IN A. Send it to the first destination.",
              "ja": "IN A の信号をバッファーで受け、最初の送り先に出力します。"
            }
          },
          {
            "id": "studio-b-mult/J4",
            "ref": "J4",
            "x": 27.778,
            "y": 86.857,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "A3"
            },
            "body": {
              "en": "A3 is a third copy. Use it to move another parameter with the same envelope.",
              "ja": "3つ目のコピーです。同じエンベロープでもう一つのパラメーターを動かせます。"
            }
          },
          {
            "id": "studio-b-mult/J5",
            "ref": "J5",
            "x": 72.222,
            "y": 24.571,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "IN B"
            },
            "body": {
              "en": "Patching B separates the banks. When B is empty, Extended controls can route A to both.",
              "ja": "接続すると B 系統が独立します。空のときに A を引き継ぐかどうかは拡張設定で選べます。"
            }
          }
        ]
      },
      {
        "id": "tzdm-b-mult-3u",
        "family": "TZDM",
        "u": 3,
        "hp": 2,
        "ports": [
          "J1",
          "J5",
          "J2",
          "J3",
          "J4",
          "J6",
          "J7",
          "J8"
        ],
        "controls": [],
        "layout": {
          "id": "tzdm-b-mult-3u",
          "module": "tzdm-b-mult",
          "units": 3,
          "hp": 2,
          "w": 9.8,
          "h": 128.5,
          "screws": [
            [
              6.295,
              3
            ],
            [
              3.505,
              125.5
            ]
          ],
          "parts": [
            {
              "ref": "J1",
              "kind": "in",
              "name": "IN A",
              "x": 4.9,
              "y": 17.07,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J2",
              "kind": "out",
              "name": "OUT",
              "x": 4.9,
              "y": 30.75,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J3",
              "kind": "out",
              "name": "OUT",
              "x": 4.9,
              "y": 44.43,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J4",
              "kind": "out",
              "name": "OUT",
              "x": 4.9,
              "y": 58.11,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J5",
              "kind": "in",
              "name": "IN B",
              "x": 4.9,
              "y": 71.79,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J6",
              "kind": "out",
              "name": "OUT",
              "x": 4.9,
              "y": 85.47,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J7",
              "kind": "out",
              "name": "OUT",
              "x": 4.9,
              "y": 99.15,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J8",
              "kind": "out",
              "name": "OUT",
              "x": 4.9,
              "y": 112.83,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            }
          ]
        },
        "points": [
          {
            "id": "tzdm-b-mult-3u/J1",
            "ref": "J1",
            "x": 50,
            "y": 13.284,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "IN A"
            },
            "body": {
              "en": "The source shared by the buffered outputs.",
              "ja": "複数の出力に送る信号をつなぎます。"
            }
          },
          {
            "id": "tzdm-b-mult-3u/J2",
            "ref": "J2",
            "x": 50,
            "y": 23.93,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "A1"
            },
            "body": {
              "en": "A1 carries a buffered copy of IN A. Send it to the first destination.",
              "ja": "IN A の信号をバッファーで受け、最初の送り先に出力します。"
            }
          },
          {
            "id": "tzdm-b-mult-3u/J4",
            "ref": "J4",
            "x": 50,
            "y": 45.222,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "A3"
            },
            "body": {
              "en": "A3 is a third copy. Use it to move another parameter with the same envelope.",
              "ja": "3つ目のコピーです。同じエンベロープでもう一つのパラメーターを動かせます。"
            }
          },
          {
            "id": "tzdm-b-mult-3u/J5",
            "ref": "J5",
            "x": 50,
            "y": 55.868,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "IN B"
            },
            "body": {
              "en": "Patching B separates the banks. When B is empty, Extended controls can route A to both.",
              "ja": "接続すると B 系統が独立します。空のときに A を引き継ぐかどうかは拡張設定で選べます。"
            }
          }
        ]
      },
      {
        "id": "tzdm-b-mult-1u",
        "family": "TZDM",
        "u": 1,
        "hp": 6,
        "ports": [
          "J1",
          "J2",
          "J3",
          "J4"
        ],
        "controls": [],
        "layout": {
          "id": "tzdm-b-mult-1u",
          "module": "tzdm-b-mult",
          "units": 1,
          "hp": 6,
          "w": 30,
          "h": 39.65,
          "screws": [
            [
              23.955,
              3
            ],
            [
              6.045,
              36.65
            ]
          ],
          "parts": [
            {
              "ref": "J1",
              "kind": "in",
              "name": "IN",
              "x": 6.4,
              "y": 13.775,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J2",
              "kind": "out",
              "name": "OUT",
              "x": 18.6,
              "y": 15.875,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J3",
              "kind": "out",
              "name": "OUT",
              "x": 6.4,
              "y": 23.775,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J4",
              "kind": "out",
              "name": "OUT",
              "x": 18.6,
              "y": 25.875,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            }
          ]
        },
        "points": [
          {
            "id": "tzdm-b-mult-1u/J1",
            "ref": "J1",
            "x": 21.333,
            "y": 34.741,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "IN A"
            },
            "body": {
              "en": "The source shared by the buffered outputs.",
              "ja": "複数の出力に送る信号をつなぎます。"
            }
          },
          {
            "id": "tzdm-b-mult-1u/J2",
            "ref": "J2",
            "x": 62.0,
            "y": 40.038,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "A1"
            },
            "body": {
              "en": "A1 carries a buffered copy of IN A. Send it to the first destination.",
              "ja": "IN A の信号をバッファーで受け、最初の送り先に出力します。"
            }
          },
          {
            "id": "tzdm-b-mult-1u/J4",
            "ref": "J4",
            "x": 62.0,
            "y": 65.259,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "A3"
            },
            "body": {
              "en": "A3 is a third copy. Use it to move another parameter with the same envelope.",
              "ja": "3つ目のコピーです。同じエンベロープでもう一つのパラメーターを動かせます。"
            }
          }
        ],
        "routing": {
          "nodes": [
            {
              "id": "J1",
              "label": {
                "en": "IN"
              },
              "refs": [
                "J1"
              ],
              "role": "in",
              "color": "#73baff",
              "x": 56,
              "y": 10,
              "w": 208,
              "h": 36
            },
            {
              "id": "bank0",
              "label": {
                "en": "Buffer",
                "ja": "バッファー"
              },
              "refs": [],
              "role": "process",
              "color": "#b49bff",
              "x": 56,
              "y": 74,
              "w": 208,
              "h": 36
            },
            {
              "id": "J2",
              "label": {
                "en": "A1"
              },
              "refs": [
                "J2"
              ],
              "role": "out",
              "color": "#54d9ba",
              "x": 6,
              "y": 138,
              "w": 94.66666666666667,
              "h": 36
            },
            {
              "id": "J3",
              "label": {
                "en": "A2"
              },
              "refs": [
                "J3"
              ],
              "role": "out",
              "color": "#54d9ba",
              "x": 112.66666666666666,
              "y": 138,
              "w": 94.66666666666667,
              "h": 36
            },
            {
              "id": "J4",
              "label": {
                "en": "A3"
              },
              "refs": [
                "J4"
              ],
              "role": "out",
              "color": "#54d9ba",
              "x": 219.33333333333334,
              "y": 138,
              "w": 94.66666666666667,
              "h": 36
            }
          ],
          "edges": [
            [
              "bank0",
              "J2"
            ],
            [
              "bank0",
              "J3"
            ],
            [
              "bank0",
              "J4"
            ],
            [
              "J1",
              "bank0"
            ]
          ],
          "conditional": [],
          "width": 320,
          "height": 184,
          "description": {
            "en": "This panel has a single bank. Its input is sent to three jacks.",
            "ja": "このパネルは1系統です。入力を3つの端子に分配します。"
          }
        }
      }
    ],
    "markdown": {
      "en": "## Buffered Multiple\nA buffered splitter sends one control voltage to several destinations. The 3U version also has an independent B bank.\n\n### Patch tip\nPatch one envelope to both timbre and pitch.",
      "ja": "## バッファード・マルチプル\n電圧を複数の行き先に分配。B に入力がないときは A の信号を引き継ぎます。\n\n### パッチのヒント\n1つのエンベロープを音色とピッチの両方へ送れます。"
    },
    "baseProperties": {
      "id": "instance ID within rack",
      "type": "module definition ID",
      "t": "model code",
      "panelId": "panel ID",
      "row": "row index",
      "hp": "left edge in HP",
      "alias": "display name",
      "color": "label color",
      "locked": "position lock",
      "muted": "mute",
      "p": "physical parameters by reference",
      "markdown": "localized notes",
      "properties": "user fields with own ID"
    },
    "extensions": [
      {
        "id": "tzdm.b-mult.normalizeB",
        "bind": "normalizeB",
        "label": {
          "en": "Feed A into empty B",
          "ja": "B の未接続時に A を送る"
        },
        "default": true,
        "type": "boolean",
        "requires": "J5"
      },
      {
        "id": "audio.trim",
        "bind": "trim",
        "type": "number",
        "label": {
          "en": "Output trim",
          "ja": "出力補正"
        },
        "min": 0,
        "max": 1.5,
        "step": 0.01,
        "default": 1
      },
      {
        "id": "audio.invert",
        "bind": "invert",
        "type": "boolean",
        "label": {
          "en": "Invert polarity",
          "ja": "極性を反転"
        },
        "default": false
      }
    ],
    "routing": {
      "nodes": [
        {
          "id": "J1",
          "label": {
            "en": "IN A"
          },
          "refs": [
            "J1"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J5",
          "label": {
            "en": "IN B"
          },
          "refs": [
            "J5"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "bank0",
          "label": {
            "en": "Buffer",
            "ja": "バッファー"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "bank1",
          "label": {
            "en": "Buffer",
            "ja": "バッファー"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "J2",
          "label": {
            "en": "A1"
          },
          "refs": [
            "J2"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J3",
          "label": {
            "en": "A2"
          },
          "refs": [
            "J3"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J4",
          "label": {
            "en": "A3"
          },
          "refs": [
            "J4"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J6",
          "label": {
            "en": "B1"
          },
          "refs": [
            "J6"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J7",
          "label": {
            "en": "B2"
          },
          "refs": [
            "J7"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J8",
          "label": {
            "en": "B3"
          },
          "refs": [
            "J8"
          ],
          "role": "out",
          "color": "#54d9ba"
        }
      ],
      "edges": [
        [
          "J1",
          "bank0"
        ],
        [
          "J5",
          "bank1"
        ],
        [
          "J1",
          "bank1"
        ],
        [
          "bank0",
          "J2"
        ],
        [
          "bank0",
          "J3"
        ],
        [
          "bank0",
          "J4"
        ],
        [
          "bank1",
          "J6"
        ],
        [
          "bank1",
          "J7"
        ],
        [
          "bank1",
          "J8"
        ]
      ],
      "conditional": [["J1", "bank1"]],
      "description": {
        "en": "Patch one envelope to both timbre and pitch.",
        "ja": "1つのエンベロープを音色とピッチの両方へ送れます。"
      }
    },
    "ports": [
      {
        "ref": "J1",
        "dir": "in",
        "label": {
          "en": "IN A"
        }
      },
      {
        "ref": "J5",
        "dir": "in",
        "label": {
          "en": "IN B"
        }
      },
      {
        "ref": "J2",
        "dir": "out",
        "label": {
          "en": "A1"
        }
      },
      {
        "ref": "J3",
        "dir": "out",
        "label": {
          "en": "A2"
        }
      },
      {
        "ref": "J4",
        "dir": "out",
        "label": {
          "en": "A3"
        }
      },
      {
        "ref": "J6",
        "dir": "out",
        "label": {
          "en": "B1"
        }
      },
      {
        "ref": "J7",
        "dir": "out",
        "label": {
          "en": "B2"
        }
      },
      {
        "ref": "J8",
        "dir": "out",
        "label": {
          "en": "B3"
        }
      }
    ]
  },
  "FOLD": {
    "schemaVersion": 1,
    "id": "tzdm-fold",
    "name": {
      "en": "Wavefolder",
      "ja": "ウェーブフォルダー"
    },
    "description": {
      "en": "Folding a waveform back on itself adds harmonics. The bias control shifts the balance between the two halves of the signal.",
      "ja": "しきい値を超えた波形を折り返して倍音を作ります。バイアスを動かすと折り返しの左右差が変わります。"
    },
    "panels": [
      {
        "id": "studio-fold",
        "family": "Studio",
        "hp": 14,
        "u": 3,
        "ports": [
          "J1",
          "J2",
          "J3",
          "J4"
        ],
        "controls": [
          "RV1",
          "RV2",
          "RV3",
          "RV4"
        ],
        "points": [
          {
            "id": "studio-fold/RV1",
            "ref": "RV1",
            "x": 50,
            "y": 31.429,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Fold"
            },
            "body": {
              "en": "Sets the drive before folding. More drive creates extra folds.",
              "ja": "折り返し前のゲイン。上げると折り返しが増えます。"
            }
          },
          {
            "id": "studio-fold/RV2",
            "ref": "RV2",
            "x": 19.355,
            "y": 63.143,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "CV Depth"
            },
            "body": {
              "en": "Scales the Fold CV input. Turn left of center to reverse it.",
              "ja": "Fold CV の深さを設定。中央より左で極性を反転します。"
            }
          },
          {
            "id": "studio-fold/RV3",
            "ref": "RV3",
            "x": 50,
            "y": 63.143,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Bias"
            },
            "body": {
              "en": "Move the center of the wave to create asymmetric harmonics.",
              "ja": "波形の中心をずらし、非対称な倍音を作ります。"
            }
          },
          {
            "id": "studio-fold/J4",
            "ref": "J4",
            "x": 86.022,
            "y": 86.857,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "OUT"
            },
            "body": {
              "en": "Send the result to a filter or to a mixer.",
              "ja": "加工した音をフィルターやミキサーへ送ります。"
            }
          }
        ]
      },
      {
        "id": "tzdm-fold-3u",
        "family": "TZDM",
        "u": 3,
        "hp": 6,
        "ports": [
          "J1",
          "J2",
          "J3",
          "J4"
        ],
        "controls": [
          "RV1",
          "RV2",
          "RV3",
          "RV4"
        ],
        "layout": {
          "id": "tzdm-fold-3u",
          "module": "tzdm-fold",
          "units": 3,
          "hp": 6,
          "w": 30,
          "h": 128.5,
          "screws": [
            [
              23.955,
              3
            ],
            [
              6.045,
              125.5
            ]
          ],
          "parts": [
            {
              "ref": "J1",
              "kind": "in",
              "name": "IN",
              "x": 6.6,
              "y": 96.5,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J2",
              "kind": "in",
              "name": "FOLD CV",
              "x": 6.6,
              "y": 64.5,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J3",
              "kind": "in",
              "name": "BIAS CV",
              "x": 6.6,
              "y": 80.5,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J4",
              "kind": "out",
              "name": "OUT",
              "x": 23.4,
              "y": 99.7,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "RV1",
              "kind": "slider",
              "name": "FOLD",
              "x": 6.6,
              "y": 32.15,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": [
                3,
                38,
                1.5
              ]
            },
            {
              "ref": "RV2",
              "kind": "trimmer",
              "name": "CV DEPTH",
              "x": 23.4,
              "y": 64.5,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "RV3",
              "kind": "knob",
              "name": "BIAS",
              "x": 23.4,
              "y": 80.5,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "RV4",
              "kind": "slider",
              "name": "LEVEL",
              "x": 23.4,
              "y": 32.15,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": [
                3,
                38,
                1.5
              ]
            }
          ]
        },
        "points": [
          {
            "id": "tzdm-fold-3u/RV1",
            "ref": "RV1",
            "x": 22,
            "y": 25.019,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Fold"
            },
            "body": {
              "en": "Sets the drive before folding. More drive creates extra folds.",
              "ja": "折り返し前のゲイン。上げると折り返しが増えます。"
            }
          },
          {
            "id": "tzdm-fold-3u/RV2",
            "ref": "RV2",
            "x": 78,
            "y": 50.195,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "CV Depth"
            },
            "body": {
              "en": "Scales the Fold CV input. Turn left of center to reverse it.",
              "ja": "Fold CV の深さを設定。中央より左で極性を反転します。"
            }
          },
          {
            "id": "tzdm-fold-3u/RV3",
            "ref": "RV3",
            "x": 78,
            "y": 62.646,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Bias"
            },
            "body": {
              "en": "Move the center of the wave to create asymmetric harmonics.",
              "ja": "波形の中心をずらし、非対称な倍音を作ります。"
            }
          },
          {
            "id": "tzdm-fold-3u/J4",
            "ref": "J4",
            "x": 78,
            "y": 77.588,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "OUT"
            },
            "body": {
              "en": "Send the result to a filter or to a mixer.",
              "ja": "加工した音をフィルターやミキサーへ送ります。"
            }
          }
        ]
      }
    ],
    "markdown": {
      "en": "## Wavefolder\nFolding a waveform back on itself adds harmonics. The bias control shifts the balance between the two halves of the signal.\n\n### Patch tip\nConnect a triangle wave and slowly raise Fold. Use Fold CV to make harmonics move.",
      "ja": "## ウェーブフォルダー\nしきい値を超えた波形を折り返して倍音を作ります。バイアスを動かすと折り返しの左右差が変わります。\n\n### パッチのヒント\n三角波をつなぎ、Fold をゆっくり上げます。Fold CV で倍音に動きを付けられます。"
    },
    "baseProperties": {
      "id": "instance ID within rack",
      "type": "module definition ID",
      "t": "model code",
      "panelId": "panel ID",
      "row": "row index",
      "hp": "left edge in HP",
      "alias": "display name",
      "color": "label color",
      "locked": "position lock",
      "muted": "mute",
      "p": "physical parameters by reference",
      "markdown": "localized notes",
      "properties": "user fields with own ID"
    },
    "extensions": [
      {
        "id": "tzdm.fold.drive",
        "bind": "drive",
        "label": {
          "en": "Pre-drive",
          "ja": "入力倍率"
        },
        "default": 1,
        "type": "number",
        "min": 0.25,
        "max": 3,
        "step": 0.05,
        "unit": "×"
      },
      {
        "id": "audio.trim",
        "bind": "trim",
        "type": "number",
        "label": {
          "en": "Output trim",
          "ja": "出力補正"
        },
        "min": 0,
        "max": 1.5,
        "step": 0.01,
        "default": 1
      },
      {
        "id": "audio.invert",
        "bind": "invert",
        "type": "boolean",
        "label": {
          "en": "Invert polarity",
          "ja": "極性を反転"
        },
        "default": false
      }
    ],
    "routing": {
      "nodes": [
        {
          "id": "J1",
          "label": {
            "en": "IN"
          },
          "refs": [
            "J1"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J2",
          "label": {
            "en": "FOLD CV"
          },
          "refs": [
            "J2"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J3",
          "label": {
            "en": "BIAS CV"
          },
          "refs": [
            "J3"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "drive",
          "label": {
            "en": "Input gain",
            "ja": "入力ゲイン"
          },
          "refs": [
            "RV1"
          ],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "RV2",
          "label": {
            "en": "CV depth",
            "ja": "CVの深さ"
          },
          "refs": [
            "RV2"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "RV3",
          "label": {
            "en": "Bias",
            "ja": "バイアス"
          },
          "refs": [
            "RV3"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "offset",
          "label": {
            "en": "Drive + offset",
            "ja": "増幅とオフセット"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "fold",
          "label": {
            "en": "Wavefold",
            "ja": "波形の折り返し"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "RV4",
          "label": {
            "en": "Level",
            "ja": "レベル"
          },
          "refs": [
            "RV4"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "J4",
          "label": {
            "en": "OUT"
          },
          "refs": [
            "J4"
          ],
          "role": "out",
          "color": "#54d9ba"
        }
      ],
      "edges": [
        [
          "offset",
          "fold"
        ],
        [
          "J1",
          "drive"
        ],
        [
          "J2",
          "RV2"
        ],
        [
          "J3",
          "RV3"
        ],
        [
          "drive",
          "offset"
        ],
        [
          "RV2",
          "offset"
        ],
        [
          "RV3",
          "offset"
        ],
        [
          "fold",
          "J4"
        ],
        [
          "RV4",
          "J4"
        ]
      ],
      "description": {
        "en": "Connect a triangle wave and slowly raise Fold. Use Fold CV to make harmonics move.",
        "ja": "三角波をつなぎ、Fold をゆっくり上げます。Fold CV で倍音に動きを付けられます。"
      }
    },
    "ports": [
      {
        "ref": "J1",
        "dir": "in",
        "label": {
          "en": "IN"
        }
      },
      {
        "ref": "J2",
        "dir": "in",
        "label": {
          "en": "FOLD CV"
        }
      },
      {
        "ref": "J3",
        "dir": "in",
        "label": {
          "en": "BIAS CV"
        }
      },
      {
        "ref": "J4",
        "dir": "out",
        "label": {
          "en": "OUT"
        }
      }
    ]
  },
  "VCF": {
    "schemaVersion": 1,
    "id": "tzdm-vcf",
    "name": {
      "en": "Low-pass Filter",
      "ja": "フィルターとVCA"
    },
    "description": {
      "en": "Cutoff places the filter edge. Resonance emphasizes it. Compare the low, band and high outputs with the same input.",
      "ja": "カットオフとレゾナンスで倍音を調整。実機設計には LP、BP、HP とゲイン制御があります。"
    },
    "panels": [
      {
        "id": "studio-vcf",
        "family": "Studio",
        "hp": 14,
        "u": 3,
        "ports": [
          "J1",
          "J2",
          "J3",
          "J5",
          "J6",
          "J7"
        ],
        "controls": [
          "RV1",
          "RV2",
          "RV4"
        ],
        "points": [
          {
            "id": "studio-vcf/RV1",
            "ref": "RV1",
            "x": 50,
            "y": 31.429,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Cutoff"
            },
            "body": {
              "en": "Lower values soften a bright source.",
              "ja": "下げると高域が抑えられます。"
            }
          },
          {
            "id": "studio-vcf/RV2",
            "ref": "RV2",
            "x": 27.368,
            "y": 62.857,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Res"
            },
            "body": {
              "en": "Emphasizes frequencies near the cutoff.",
              "ja": "カットオフ周辺の音を強調します。"
            }
          },
          {
            "id": "studio-vcf/J2",
            "ref": "J2",
            "x": 25.789,
            "y": 86.857,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "FREQ CV"
            },
            "body": {
              "en": "Patch an envelope here and adjust CV depth to sweep the cutoff.",
              "ja": "エンベロープを入れ、Depth でカットオフが動く幅と方向を決めます。"
            }
          },
          {
            "id": "studio-vcf/J5",
            "ref": "J5",
            "x": 57.895,
            "y": 86.857,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "LP"
            },
            "body": {
              "en": "The low-pass output attenuates the frequencies above the cutoff. Compare it with BP or HP.",
              "ja": "カットオフより高い周波数を抑える出力です。BP や HP と聴き比べてみてください。"
            }
          }
        ]
      },
      {
        "id": "tzdm-vcf-3u",
        "family": "TZDM",
        "u": 3,
        "hp": 8,
        "ports": [
          "J1",
          "J2",
          "J3",
          "J5",
          "J6",
          "J7"
        ],
        "controls": [
          "RV1",
          "RV2",
          "RV4"
        ],
        "layout": {
          "id": "tzdm-vcf-3u",
          "module": "tzdm-vcf",
          "units": 3,
          "hp": 8,
          "w": 40.3,
          "h": 128.5,
          "screws": [
            [
              34.255,
              3
            ],
            [
              6.045,
              125.5
            ]
          ],
          "parts": [
            {
              "ref": "J1",
              "kind": "in",
              "name": "IN",
              "x": 7,
              "y": 90.6,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J2",
              "kind": "in",
              "name": "FREQ CV",
              "x": 7,
              "y": 76.9,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J3",
              "kind": "in",
              "name": "RES CV",
              "x": 20.15,
              "y": 76.9,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J4",
              "kind": "in",
              "name": "GAIN CV",
              "x": 33.3,
              "y": 76.9,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J5",
              "kind": "out",
              "name": "LP",
              "x": 7,
              "y": 104.3,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J6",
              "kind": "out",
              "name": "BP",
              "x": 20.15,
              "y": 103.4,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J7",
              "kind": "out",
              "name": "HP",
              "x": 33.3,
              "y": 104.3,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J8",
              "kind": "out",
              "name": "OUT",
              "x": 33.3,
              "y": 90.6,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "RV1",
              "kind": "slider",
              "name": "FREQ",
              "x": 7,
              "y": 32.15,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": [
                3,
                38,
                1.5
              ]
            },
            {
              "ref": "RV2",
              "kind": "slider",
              "name": "RES",
              "x": 20.15,
              "y": 32.15,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": [
                3,
                38,
                1.5
              ]
            },
            {
              "ref": "RV3",
              "kind": "slider",
              "name": "GAIN",
              "x": 33.3,
              "y": 32.15,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": [
                3,
                38,
                1.5
              ]
            },
            {
              "ref": "RV4",
              "kind": "trimmer",
              "name": "CV DEPTH",
              "x": 7,
              "y": 61.2,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "RV5",
              "kind": "trimmer",
              "name": "CV DEPTH",
              "x": 20.15,
              "y": 61.2,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "RV6",
              "kind": "trimmer",
              "name": "CV DEPTH",
              "x": 33.3,
              "y": 61.2,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            }
          ]
        },
        "points": [
          {
            "id": "tzdm-vcf-3u/RV1",
            "ref": "RV1",
            "x": 17.37,
            "y": 25.019,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Cutoff"
            },
            "body": {
              "en": "Lower values soften a bright source.",
              "ja": "下げると高域が抑えられます。"
            }
          },
          {
            "id": "tzdm-vcf-3u/RV2",
            "ref": "RV2",
            "x": 50,
            "y": 25.019,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Res"
            },
            "body": {
              "en": "Emphasizes frequencies near the cutoff.",
              "ja": "カットオフ周辺の音を強調します。"
            }
          },
          {
            "id": "tzdm-vcf-3u/J2",
            "ref": "J2",
            "x": 17.37,
            "y": 59.844,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "FREQ CV"
            },
            "body": {
              "en": "Patch an envelope here and adjust CV depth to sweep the cutoff.",
              "ja": "エンベロープを入れ、Depth でカットオフが動く幅と方向を決めます。"
            }
          },
          {
            "id": "tzdm-vcf-3u/J5",
            "ref": "J5",
            "x": 17.37,
            "y": 81.167,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "LP"
            },
            "body": {
              "en": "The low-pass output attenuates the frequencies above the cutoff. Compare it with BP or HP.",
              "ja": "カットオフより高い周波数を抑える出力です。BP や HP と聴き比べてみてください。"
            }
          }
        ]
      }
    ],
    "markdown": {
      "en": "## Low-pass Filter\nCutoff places the filter edge. Resonance emphasizes it. Compare the low, band and high outputs with the same input.\n\n### Patch tip\nTry an envelope into FREQ CV and turn Depth up from its center.",
      "ja": "## フィルターとVCA\nカットオフとレゾナンスで倍音を調整。実機設計には LP、BP、HP とゲイン制御があります。\n\n### パッチのヒント\nFREQ CV にエンベロープをつなぎ、Depth を中央から上げてください。"
    },
    "baseProperties": {
      "id": "instance ID within rack",
      "type": "module definition ID",
      "t": "model code",
      "panelId": "panel ID",
      "row": "row index",
      "hp": "left edge in HP",
      "alias": "display name",
      "color": "label color",
      "locked": "position lock",
      "muted": "mute",
      "p": "physical parameters by reference",
      "markdown": "localized notes",
      "properties": "user fields with own ID"
    },
    "extensions": [
      {
        "id": "tzdm.vcf.ceiling",
        "bind": "ceiling",
        "label": {
          "en": "Resonance limit",
          "ja": "共振の上限"
        },
        "default": 1,
        "type": "number",
        "min": 0,
        "max": 1,
        "step": 0.01,
        "unit": "%"
      },
      {
        "id": "audio.trim",
        "bind": "trim",
        "type": "number",
        "label": {
          "en": "Output trim",
          "ja": "出力補正"
        },
        "min": 0,
        "max": 1.5,
        "step": 0.01,
        "default": 1
      },
      {
        "id": "audio.invert",
        "bind": "invert",
        "type": "boolean",
        "label": {
          "en": "Invert polarity",
          "ja": "極性を反転"
        },
        "default": false
      }
    ],
    "routing": {
      "nodes": [
        {
          "id": "J1",
          "label": {
            "en": "IN"
          },
          "refs": [
            "J1"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J2",
          "label": {
            "en": "FREQ CV"
          },
          "refs": [
            "J2"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J3",
          "label": {
            "en": "RES CV"
          },
          "refs": [
            "J3"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "input",
          "label": {
            "en": "Signal",
            "ja": "入力信号"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "frequency",
          "label": {
            "en": "Cutoff",
            "ja": "カットオフ"
          },
          "refs": [
            "RV1",
            "RV4"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "RV2",
          "label": {
            "en": "Resonance",
            "ja": "共振"
          },
          "refs": [
            "RV2"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "state",
          "label": {
            "en": "Filter core",
            "ja": "フィルター本体"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "low",
          "label": {
            "en": "Low-pass",
            "ja": "低域"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "band",
          "label": {
            "en": "Band-pass",
            "ja": "帯域"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "high",
          "label": {
            "en": "High-pass",
            "ja": "高域"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "J5",
          "label": {
            "en": "LP"
          },
          "refs": [
            "J5"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J6",
          "label": {
            "en": "BP"
          },
          "refs": [
            "J6"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J7",
          "label": {
            "en": "HP"
          },
          "refs": [
            "J7"
          ],
          "role": "out",
          "color": "#54d9ba"
        }
      ],
      "edges": [
        [
          "J1",
          "input"
        ],
        [
          "J2",
          "frequency"
        ],
        [
          "J3",
          "RV2"
        ],
        [
          "input",
          "state"
        ],
        [
          "frequency",
          "state"
        ],
        [
          "RV2",
          "state"
        ],
        [
          "state",
          "low"
        ],
        [
          "state",
          "band"
        ],
        [
          "state",
          "high"
        ],
        [
          "low",
          "J5"
        ],
        [
          "band",
          "J6"
        ],
        [
          "high",
          "J7"
        ]
      ],
      "description": {
        "en": "Try an envelope into FREQ CV and turn Depth up from its center.",
        "ja": "FREQ CV にエンベロープをつなぎ、Depth を中央から上げてください。"
      }
    },
    "ports": [
      {
        "ref": "J1",
        "dir": "in",
        "label": {
          "en": "IN"
        }
      },
      {
        "ref": "J2",
        "dir": "in",
        "label": {
          "en": "FREQ CV"
        }
      },
      {
        "ref": "J3",
        "dir": "in",
        "label": {
          "en": "RES CV"
        }
      },
      {
        "ref": "J5",
        "dir": "out",
        "label": {
          "en": "LP"
        }
      },
      {
        "ref": "J6",
        "dir": "out",
        "label": {
          "en": "BP"
        }
      },
      {
        "ref": "J7",
        "dir": "out",
        "label": {
          "en": "HP"
        }
      }
    ]
  },
  "MIX4": {
    "schemaVersion": 1,
    "id": "tzdm-mix4",
    "name": {
      "en": "Mixer",
      "ja": "4チャンネルミキサー"
    },
    "description": {
      "en": "Blend four channels and set the final level with Master. The first channel can follow an envelope in the Web model.",
      "ja": "4つの音のバランスと全体の音量を調整。各チャンネルとマスターに電圧制御があります。"
    },
    "panels": [
      {
        "id": "studio-mix4",
        "family": "Studio",
        "hp": 16,
        "u": 3,
        "ports": [
          "J1",
          "J2",
          "J3",
          "J4",
          "J6",
          "J5"
        ],
        "controls": [
          "RV1",
          "RV2",
          "RV3",
          "RV4",
          "RV5"
        ],
        "points": [
          {
            "id": "studio-mix4/J1",
            "ref": "J1",
            "x": 15.179,
            "y": 86.857,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "IN 1"
            },
            "body": {
              "en": "The first channel has a dedicated control input. Patch your main voice here.",
              "ja": "専用の CV 入力を備えた1番チャンネルです。主音をここに入れます。"
            }
          },
          {
            "id": "studio-mix4/RV1",
            "ref": "RV1",
            "x": 15.179,
            "y": 34.857,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Ch 1"
            },
            "body": {
              "en": "Sets the first channel level before the four channels are summed.",
              "ja": "4入力を足す前に、チャンネル1の音量を調整します。"
            }
          },
          {
            "id": "studio-mix4/J6",
            "ref": "J6",
            "x": 15.625,
            "y": 69.714,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "CV 1"
            },
            "body": {
              "en": "An envelope scales channel 1. Leave it empty to use the fader alone.",
              "ja": "エンベロープでチャンネル1の音量を動かします。空ならフェーダーだけで決まります。"
            }
          },
          {
            "id": "studio-mix4/RV5",
            "ref": "RV5",
            "x": 50,
            "y": 65.429,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Master"
            },
            "body": {
              "en": "Sets the level of the combined signal.",
              "ja": "ミックスした信号全体のレベルです。"
            }
          }
        ]
      },
      {
        "id": "tzdm-mix4-3u",
        "family": "TZDM",
        "u": 3,
        "hp": 10,
        "ports": [
          "J1",
          "J2",
          "J3",
          "J4",
          "J6",
          "J5"
        ],
        "controls": [
          "RV1",
          "RV2",
          "RV3",
          "RV4",
          "RV5"
        ],
        "layout": {
          "id": "tzdm-mix4-3u",
          "module": "tzdm-mix4",
          "units": 3,
          "hp": 10,
          "w": 50.5,
          "h": 128.5,
          "screws": [
            [
              44.455,
              3
            ],
            [
              6.045,
              125.5
            ]
          ],
          "parts": [
            {
              "ref": "J1",
              "kind": "in",
              "name": "IN 1",
              "x": 6.05,
              "y": 102.2,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J2",
              "kind": "in",
              "name": "IN 2",
              "x": 15.65,
              "y": 102.2,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J3",
              "kind": "in",
              "name": "IN 3",
              "x": 25.25,
              "y": 102.2,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J4",
              "kind": "in",
              "name": "IN 4",
              "x": 34.85,
              "y": 102.2,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J5",
              "kind": "out",
              "name": "OUT",
              "x": 44.45,
              "y": 102.2,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J6",
              "kind": "in",
              "name": "CV 1",
              "x": 6.05,
              "y": 88.4,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J7",
              "kind": "in",
              "name": "CV 2",
              "x": 15.65,
              "y": 88.4,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J8",
              "kind": "in",
              "name": "CV 3",
              "x": 25.25,
              "y": 88.4,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J9",
              "kind": "in",
              "name": "CV 4",
              "x": 34.85,
              "y": 88.4,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J10",
              "kind": "in",
              "name": "M CV",
              "x": 44.45,
              "y": 88.4,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "RV1",
              "kind": "slider",
              "name": "LEVEL 1",
              "x": 6.05,
              "y": 32.15,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": [
                3,
                38,
                1.5
              ]
            },
            {
              "ref": "RV2",
              "kind": "slider",
              "name": "LEVEL 2",
              "x": 15.65,
              "y": 32.15,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": [
                3,
                38,
                1.5
              ]
            },
            {
              "ref": "RV3",
              "kind": "slider",
              "name": "LEVEL 3",
              "x": 25.25,
              "y": 32.15,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": [
                3,
                38,
                1.5
              ]
            },
            {
              "ref": "RV4",
              "kind": "slider",
              "name": "LEVEL 4",
              "x": 34.85,
              "y": 32.15,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": [
                3,
                38,
                1.5
              ]
            },
            {
              "ref": "RV5",
              "kind": "slider",
              "name": "MASTER",
              "x": 44.45,
              "y": 32.15,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": [
                3,
                38,
                1.5
              ]
            },
            {
              "ref": "RV6",
              "kind": "trimmer",
              "name": "DEPTH",
              "x": 6.15,
              "y": 61.2,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "RV7",
              "kind": "trimmer",
              "name": "DEPTH",
              "x": 15.65,
              "y": 72.8,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "RV8",
              "kind": "trimmer",
              "name": "DEPTH",
              "x": 25.25,
              "y": 61.2,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "RV9",
              "kind": "trimmer",
              "name": "DEPTH",
              "x": 34.85,
              "y": 72.8,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "RV10",
              "kind": "trimmer",
              "name": "DEPTH",
              "x": 44.35,
              "y": 61.2,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "D11",
              "kind": "lamp",
              "name": "CLIP",
              "x": 44.45,
              "y": 112.6,
              "bore": 3.4,
              "centred": false,
              "red": true,
              "window": []
            }
          ]
        },
        "points": [
          {
            "id": "tzdm-mix4-3u/J1",
            "ref": "J1",
            "x": 11.98,
            "y": 79.533,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "IN 1"
            },
            "body": {
              "en": "The first channel has a dedicated control input. Patch your main voice here.",
              "ja": "専用の CV 入力を備えた1番チャンネルです。主音をここに入れます。"
            }
          },
          {
            "id": "tzdm-mix4-3u/RV1",
            "ref": "RV1",
            "x": 11.98,
            "y": 25.019,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Ch 1"
            },
            "body": {
              "en": "Sets the first channel level before the four channels are summed.",
              "ja": "4入力を足す前に、チャンネル1の音量を調整します。"
            }
          },
          {
            "id": "tzdm-mix4-3u/J6",
            "ref": "J6",
            "x": 11.98,
            "y": 68.794,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "CV 1"
            },
            "body": {
              "en": "An envelope scales channel 1. Leave it empty to use the fader alone.",
              "ja": "エンベロープでチャンネル1の音量を動かします。空ならフェーダーだけで決まります。"
            }
          },
          {
            "id": "tzdm-mix4-3u/RV5",
            "ref": "RV5",
            "x": 88.02,
            "y": 25.019,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Master"
            },
            "body": {
              "en": "Sets the level of the combined signal.",
              "ja": "ミックスした信号全体のレベルです。"
            }
          }
        ]
      }
    ],
    "markdown": {
      "en": "## Mixer\nBlend four channels and set the final level with Master. The first channel can follow an envelope in the Web model.\n\n### Patch tip\nStart with one channel, then bring in the second voice.",
      "ja": "## 4チャンネルミキサー\n4つの音のバランスと全体の音量を調整。各チャンネルとマスターに電圧制御があります。\n\n### パッチのヒント\n一つずつチャンネルを開き、音色の重なりを聴きます。"
    },
    "baseProperties": {
      "id": "instance ID within rack",
      "type": "module definition ID",
      "t": "model code",
      "panelId": "panel ID",
      "row": "row index",
      "hp": "left edge in HP",
      "alias": "display name",
      "color": "label color",
      "locked": "position lock",
      "muted": "mute",
      "p": "physical parameters by reference",
      "markdown": "localized notes",
      "properties": "user fields with own ID"
    },
    "extensions": [
      {
        "id": "tzdm.mix4.limitMix",
        "bind": "limitMix",
        "label": {
          "en": "Soft clip",
          "ja": "ソフトクリップ"
        },
        "default": true,
        "type": "boolean"
      },
      {
        "id": "audio.trim",
        "bind": "trim",
        "type": "number",
        "label": {
          "en": "Output trim",
          "ja": "出力補正"
        },
        "min": 0,
        "max": 1.5,
        "step": 0.01,
        "default": 1
      },
      {
        "id": "audio.invert",
        "bind": "invert",
        "type": "boolean",
        "label": {
          "en": "Invert polarity",
          "ja": "極性を反転"
        },
        "default": false
      }
    ],
    "routing": {
      "nodes": [
        {
          "id": "J1",
          "label": {
            "en": "IN 1"
          },
          "refs": [
            "J1"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J2",
          "label": {
            "en": "IN 2"
          },
          "refs": [
            "J2"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J3",
          "label": {
            "en": "IN 3"
          },
          "refs": [
            "J3"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J4",
          "label": {
            "en": "IN 4"
          },
          "refs": [
            "J4"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J6",
          "label": {
            "en": "CV 1"
          },
          "refs": [
            "J6"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "RV1",
          "label": {
            "en": "× 1"
          },
          "refs": [
            "RV1"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "RV2",
          "label": {
            "en": "× 2"
          },
          "refs": [
            "RV2"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "RV3",
          "label": {
            "en": "× 3"
          },
          "refs": [
            "RV3"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "RV4",
          "label": {
            "en": "× 4"
          },
          "refs": [
            "RV4"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "sum",
          "label": {
            "en": "Sum",
            "ja": "加算"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "RV5",
          "label": {
            "en": "Master",
            "ja": "マスター"
          },
          "refs": [
            "RV5"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "J5",
          "label": {
            "en": "OUT"
          },
          "refs": [
            "J5"
          ],
          "role": "out",
          "color": "#54d9ba"
        }
      ],
      "edges": [
        [
          "J1",
          "RV1"
        ],
        [
          "J2",
          "RV2"
        ],
        [
          "J3",
          "RV3"
        ],
        [
          "J4",
          "RV4"
        ],
        [
          "J6",
          "RV1"
        ],
        [
          "RV1",
          "sum"
        ],
        [
          "RV2",
          "sum"
        ],
        [
          "RV3",
          "sum"
        ],
        [
          "RV4",
          "sum"
        ],
        [
          "sum",
          "RV5"
        ],
        [
          "RV5",
          "J5"
        ]
      ],
      "description": {
        "en": "Start with one channel, then bring in the second voice.",
        "ja": "一つずつチャンネルを開き、音色の重なりを聴きます。"
      }
    },
    "ports": [
      {
        "ref": "J1",
        "dir": "in",
        "label": {
          "en": "IN 1"
        }
      },
      {
        "ref": "J2",
        "dir": "in",
        "label": {
          "en": "IN 2"
        }
      },
      {
        "ref": "J3",
        "dir": "in",
        "label": {
          "en": "IN 3"
        }
      },
      {
        "ref": "J4",
        "dir": "in",
        "label": {
          "en": "IN 4"
        }
      },
      {
        "ref": "J6",
        "dir": "in",
        "label": {
          "en": "CV 1"
        }
      },
      {
        "ref": "J5",
        "dir": "out",
        "label": {
          "en": "OUT"
        }
      }
    ]
  },
  "OUT": {
    "schemaVersion": 1,
    "id": "tzdm-out",
    "name": {
      "en": "Output",
      "ja": "出力"
    },
    "description": {
      "en": "Stereo output and a scope for the whole rack. Patch L alone for a mono signal in both speakers.",
      "ja": "左右の信号を出力します。L のみに接続するとモノラルになります。"
    },
    "panels": [
      {
        "id": "studio-out",
        "family": "Studio",
        "hp": 16,
        "u": 3,
        "ports": [
          "L",
          "R"
        ],
        "controls": [
          "VOL"
        ],
        "points": [
          {
            "id": "studio-out/L",
            "ref": "L",
            "x": 20.27,
            "y": 86.286,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "L / MONO"
            },
            "body": {
              "en": "With no cable in R, this input supplies both speakers.",
              "ja": "R が空のときは、この入力を左右の両方に送ります。"
            }
          },
          {
            "id": "studio-out/R",
            "ref": "R",
            "x": 79.73,
            "y": 86.286,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "R"
            },
            "body": {
              "en": "Connect a second signal for stereo. This breaks the copy from L.",
              "ja": "右の信号をつなぐと L からのコピーが外れ、左右を別々に送れます。"
            }
          },
          {
            "id": "studio-out/VOL",
            "ref": "VOL",
            "x": 50,
            "y": 70.571,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "Volume"
            },
            "body": {
              "en": "Adjusts the final listening level.",
              "ja": "試聴音量を調整します。"
            }
          }
        ]
      }
    ],
    "markdown": {
      "en": "## Output\nStereo output and a scope for the whole rack. Patch L alone for a mono signal in both speakers.\n\n### Patch tip\nStart with the volume low. The screen shows the mix when playing.",
      "ja": "## 出力\n左右の信号を出力します。L のみに接続するとモノラルになります。\n\n### パッチのヒント\n音量を下げた状態から始めます。再生時はミックス波形を表示します。"
    },
    "baseProperties": {
      "id": "instance ID within rack",
      "type": "module definition ID",
      "t": "model code",
      "panelId": "panel ID",
      "row": "row index",
      "hp": "left edge in HP",
      "alias": "display name",
      "color": "label color",
      "locked": "position lock",
      "muted": "mute",
      "p": "physical parameters by reference",
      "markdown": "localized notes",
      "properties": "user fields with own ID"
    },
    "extensions": [
      {
        "id": "tzdm.out.dim",
        "bind": "dim",
        "label": {
          "en": "Dim output · −20 dB",
          "ja": "小音量 · −20 dB"
        },
        "default": false,
        "type": "boolean"
      }
    ],
    "routing": {
      "nodes": [
        {
          "id": "L",
          "label": {
            "en": "L / MONO"
          },
          "refs": [
            "L"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "R",
          "label": {
            "en": "R"
          },
          "refs": [
            "R"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "left",
          "label": {
            "en": "Left",
            "ja": "左"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "right",
          "label": {
            "en": "Right",
            "ja": "右"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "VOL",
          "label": {
            "en": "Output level",
            "ja": "出力レベル"
          },
          "refs": [
            "VOL"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "lim",
          "label": {
            "en": "DC filter + limiter",
            "ja": "直流除去 + リミッター"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "speakers",
          "label": {
            "en": "Stereo out",
            "ja": "ステレオ出力"
          },
          "refs": [],
          "role": "out",
          "color": "#54d9ba"
        }
      ],
      "edges": [
        [
          "L",
          "left"
        ],
        [
          "R",
          "right"
        ],
        [
          "L",
          "right"
        ],
        [
          "left",
          "VOL"
        ],
        [
          "right",
          "VOL"
        ],
        [
          "VOL",
          "lim"
        ],
        [
          "lim",
          "speakers"
        ]
      ],
      "conditional": [["L", "right"]],
      "description": {
        "en": "Start with the volume low. The screen shows the mix when playing.",
        "ja": "音量を下げた状態から始めます。再生時はミックス波形を表示します。"
      }
    },
    "ports": [
      {
        "ref": "L",
        "dir": "in",
        "label": {
          "en": "L / MONO"
        }
      },
      {
        "ref": "R",
        "dir": "in",
        "label": {
          "en": "R"
        }
      }
    ]
  },
  "KEY": {
    "schemaVersion": 1,
    "id": "tzdm-key",
    "name": {
      "en": "Keyboard",
      "ja": "鍵盤"
    },
    "description": {
      "en": "A compact keyboard generates pitch voltages and a gate while a key is held.",
      "ja": "ピッチとゲートを出力する小型鍵盤です。"
    },
    "panels": [
      {
        "id": "studio-key",
        "family": "Studio",
        "hp": 13,
        "u": 3,
        "ports": [
          "P",
          "G"
        ],
        "controls": [],
        "points": [
          {
            "id": "studio-key/P",
            "ref": "P",
            "x": 27.326,
            "y": 86.857,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "PITCH"
            },
            "body": {
              "en": "Pitch follows the last key. Connect to OSC 1V/OCT, then play A through K.",
              "ja": "OSC の 1V/OCT に接続し、A 〜 K の鍵盤で音程を指定します。"
            }
          },
          {
            "id": "studio-key/G",
            "ref": "G",
            "x": 72.674,
            "y": 86.857,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "GATE"
            },
            "body": {
              "en": "The gate stays high while a key is held. Patch it to AR in ASR mode.",
              "ja": "押鍵中はゲートが高くなります。ASR モードの AR に入れてみてください。"
            }
          }
        ]
      }
    ],
    "markdown": {
      "en": "## Keyboard\nA compact keyboard generates pitch voltages and a gate while a key is held.\n\n### Patch tip\nConnect pitch to OSC and gate to AR.",
      "ja": "## 鍵盤\nピッチとゲートを出力する小型鍵盤です。\n\n### パッチのヒント\nピッチは OSC、ゲートは AR に接続します。"
    },
    "baseProperties": {
      "id": "instance ID within rack",
      "type": "module definition ID",
      "t": "model code",
      "panelId": "panel ID",
      "row": "row index",
      "hp": "left edge in HP",
      "alias": "display name",
      "color": "label color",
      "locked": "position lock",
      "muted": "mute",
      "p": "physical parameters by reference",
      "markdown": "localized notes",
      "properties": "user fields with own ID"
    },
    "extensions": [
      {
        "id": "tzdm.key.transpose",
        "bind": "transpose",
        "label": {
          "en": "Transpose",
          "ja": "移調"
        },
        "default": 0,
        "type": "number",
        "min": -24,
        "max": 24,
        "step": 1,
        "unit": "st"
      },
      {
        "id": "audio.trim",
        "bind": "trim",
        "type": "number",
        "label": {
          "en": "Output trim",
          "ja": "出力補正"
        },
        "min": 0,
        "max": 1.5,
        "step": 0.01,
        "default": 1
      },
      {
        "id": "audio.invert",
        "bind": "invert",
        "type": "boolean",
        "label": {
          "en": "Invert polarity",
          "ja": "極性を反転"
        },
        "default": false
      }
    ],
    "routing": {
      "nodes": [
        {
          "id": "keyboard",
          "label": {
            "en": "Keyboard",
            "ja": "鍵盤"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "pitch",
          "label": {
            "en": "Note → voltage",
            "ja": "音程 → 電圧"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "gate",
          "label": {
            "en": "Key down",
            "ja": "押鍵"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "P",
          "label": {
            "en": "PITCH"
          },
          "refs": [
            "P"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "G",
          "label": {
            "en": "GATE"
          },
          "refs": [
            "G"
          ],
          "role": "out",
          "color": "#54d9ba"
        }
      ],
      "edges": [
        [
          "keyboard",
          "pitch"
        ],
        [
          "keyboard",
          "gate"
        ],
        [
          "pitch",
          "P"
        ],
        [
          "gate",
          "G"
        ]
      ],
      "description": {
        "en": "Connect pitch to OSC and gate to AR.",
        "ja": "ピッチは OSC、ゲートは AR に接続します。"
      }
    },
    "ports": [
      {
        "ref": "P",
        "dir": "out",
        "label": {
          "en": "PITCH"
        }
      },
      {
        "ref": "G",
        "dir": "out",
        "label": {
          "en": "GATE"
        }
      }
    ]
  },
  "NOISE": {
    "schemaVersion": 1,
    "id": "tzdm-noise",
    "name": {
      "en": "Noise Source",
      "ja": "ノイズ音源"
    },
    "description": {
      "en": "Four related noise colors are available at once. White is bright, while brown concentrates energy lower in the spectrum.",
      "ja": "ホワイト、ピンク、ブルー、ブラウンの4色のノイズを同時に出力します。"
    },
    "panels": [
      {
        "id": "tzdm-noise-3u",
        "family": "TZDM",
        "u": 3,
        "hp": 3,
        "ports": [
          "J1",
          "J2",
          "J3",
          "J4"
        ],
        "controls": [],
        "layout": {
          "id": "tzdm-noise-3u",
          "module": "tzdm-noise",
          "units": 3,
          "hp": 3,
          "w": 14.9,
          "h": 128.5,
          "screws": [
            [
              11.395,
              3
            ],
            [
              3.505,
              125.5
            ]
          ],
          "parts": [
            {
              "ref": "J1",
              "kind": "out",
              "name": "WHITE",
              "x": 7.45,
              "y": 17.07,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J2",
              "kind": "out",
              "name": "PINK",
              "x": 7.45,
              "y": 30.97,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J3",
              "kind": "out",
              "name": "BLUE",
              "x": 7.45,
              "y": 44.87,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J4",
              "kind": "out",
              "name": "BROWN",
              "x": 7.45,
              "y": 58.77,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            }
          ]
        },
        "points": [
          {
            "id": "tzdm-noise-3u/J1",
            "ref": "J1",
            "x": 50,
            "y": 13.284,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "WHITE"
            },
            "body": {
              "en": "White noise is the unfiltered source for all four outputs.",
              "ja": "色付け前のホワイトノイズです。ほかの3出力もここから作ります。"
            }
          },
          {
            "id": "tzdm-noise-3u/J2",
            "ref": "J2",
            "x": 50,
            "y": 24.101,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "PINK"
            },
            "body": {
              "en": "The pink approximation smooths the white source for a softer sound.",
              "ja": "元の白色雑音を平滑化したピンクノイズの近似です。高域が穏やかになります。"
            }
          },
          {
            "id": "tzdm-noise-3u/J3",
            "ref": "J3",
            "x": 50,
            "y": 34.918,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "BLUE"
            },
            "body": {
              "en": "Taking the difference between samples emphasizes fast changes.",
              "ja": "連続するサンプルの差を取り、速い変化を強調した出力です。"
            }
          },
          {
            "id": "tzdm-noise-3u/J4",
            "ref": "J4",
            "x": 50,
            "y": 45.735,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "BROWN"
            },
            "body": {
              "en": "Accumulating random steps gives a low, slowly drifting source.",
              "ja": "ランダムな変化を積み重ね、低域に寄ったゆっくり揺れる信号を作ります。"
            }
          }
        ]
      },
      {
        "id": "tzdm-noise-1u",
        "family": "TZDM",
        "u": 1,
        "hp": 8,
        "ports": [
          "J1",
          "J2",
          "J3",
          "J4"
        ],
        "controls": [],
        "layout": {
          "id": "tzdm-noise-1u",
          "module": "tzdm-noise",
          "units": 1,
          "hp": 8,
          "w": 40.3,
          "h": 39.65,
          "screws": [
            [
              34.255,
              3
            ],
            [
              6.045,
              36.65
            ]
          ],
          "parts": [
            {
              "ref": "J1",
              "kind": "out",
              "name": "WHITE",
              "x": 11.54,
              "y": 13.775,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J2",
              "kind": "out",
              "name": "PINK",
              "x": 23.74,
              "y": 15.875,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J3",
              "kind": "out",
              "name": "BLUE",
              "x": 11.54,
              "y": 23.775,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J4",
              "kind": "out",
              "name": "BROWN",
              "x": 23.74,
              "y": 25.875,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            }
          ]
        },
        "points": [
          {
            "id": "tzdm-noise-1u/J1",
            "ref": "J1",
            "x": 28.635,
            "y": 34.741,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "WHITE"
            },
            "body": {
              "en": "White noise is the unfiltered source for all four outputs.",
              "ja": "色付け前のホワイトノイズです。ほかの3出力もここから作ります。"
            }
          },
          {
            "id": "tzdm-noise-1u/J2",
            "ref": "J2",
            "x": 58.908,
            "y": 40.038,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "PINK"
            },
            "body": {
              "en": "The pink approximation smooths the white source for a softer sound.",
              "ja": "元の白色雑音を平滑化したピンクノイズの近似です。高域が穏やかになります。"
            }
          },
          {
            "id": "tzdm-noise-1u/J3",
            "ref": "J3",
            "x": 28.635,
            "y": 59.962,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "BLUE"
            },
            "body": {
              "en": "Taking the difference between samples emphasizes fast changes.",
              "ja": "連続するサンプルの差を取り、速い変化を強調した出力です。"
            }
          },
          {
            "id": "tzdm-noise-1u/J4",
            "ref": "J4",
            "x": 58.908,
            "y": 65.259,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "BROWN"
            },
            "body": {
              "en": "Accumulating random steps gives a low, slowly drifting source.",
              "ja": "ランダムな変化を積み重ね、低域に寄ったゆっくり揺れる信号を作ります。"
            }
          }
        ]
      }
    ],
    "markdown": {
      "en": "## Noise Source\nFour related noise colors are available at once. White is bright, while brown concentrates energy lower in the spectrum.\n\n### Patch tip\nTry pink noise as a source for the sample and hold.",
      "ja": "## ノイズ音源\nホワイト、ピンク、ブルー、ブラウンの4色のノイズを同時に出力します。\n\n### パッチのヒント\nピンクノイズをサンプル＆ホールドの入力に試せます。"
    },
    "baseProperties": {
      "id": "instance ID within rack",
      "type": "module definition ID",
      "t": "model code",
      "panelId": "panel ID",
      "row": "row index",
      "hp": "left edge in HP",
      "alias": "display name",
      "color": "label color",
      "locked": "position lock",
      "muted": "mute",
      "p": "physical parameters by reference",
      "markdown": "localized notes",
      "properties": "user fields with own ID"
    },
    "extensions": [
      {
        "id": "audio.trim",
        "bind": "trim",
        "type": "number",
        "label": {
          "en": "Output trim",
          "ja": "出力補正"
        },
        "min": 0,
        "max": 1.5,
        "step": 0.01,
        "default": 1
      },
      {
        "id": "audio.invert",
        "bind": "invert",
        "type": "boolean",
        "label": {
          "en": "Invert polarity",
          "ja": "極性を反転"
        },
        "default": false
      }
    ],
    "routing": {
      "nodes": [
        {
          "id": "rng",
          "label": {
            "en": "Random source",
            "ja": "乱数源"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "raw",
          "label": {
            "en": "Direct",
            "ja": "直接"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "pink",
          "label": {
            "en": "Low-pass",
            "ja": "低域通過"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "blue",
          "label": {
            "en": "Difference",
            "ja": "差分"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "brown",
          "label": {
            "en": "Integrate",
            "ja": "積分"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "J1",
          "label": {
            "en": "WHITE"
          },
          "refs": [
            "J1"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J2",
          "label": {
            "en": "PINK"
          },
          "refs": [
            "J2"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J3",
          "label": {
            "en": "BLUE"
          },
          "refs": [
            "J3"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J4",
          "label": {
            "en": "BROWN"
          },
          "refs": [
            "J4"
          ],
          "role": "out",
          "color": "#54d9ba"
        }
      ],
      "edges": [
        [
          "rng",
          "raw"
        ],
        [
          "rng",
          "pink"
        ],
        [
          "rng",
          "blue"
        ],
        [
          "rng",
          "brown"
        ],
        [
          "raw",
          "J1"
        ],
        [
          "pink",
          "J2"
        ],
        [
          "blue",
          "J3"
        ],
        [
          "brown",
          "J4"
        ]
      ],
      "description": {
        "en": "Try pink noise as a source for the sample and hold.",
        "ja": "ピンクノイズをサンプル＆ホールドの入力に試せます。"
      }
    },
    "ports": [
      {
        "ref": "J1",
        "dir": "out",
        "label": {
          "en": "WHITE"
        }
      },
      {
        "ref": "J2",
        "dir": "out",
        "label": {
          "en": "PINK"
        }
      },
      {
        "ref": "J3",
        "dir": "out",
        "label": {
          "en": "BLUE"
        }
      },
      {
        "ref": "J4",
        "dir": "out",
        "label": {
          "en": "BROWN"
        }
      }
    ]
  },
  "SH": {
    "schemaVersion": 1,
    "id": "tzdm-sh",
    "name": {
      "en": "Sample & Hold",
      "ja": "サンプル＆ホールド"
    },
    "description": {
      "en": "Sample a signal on a rising trigger, hold it and smooth the changes with slew.",
      "ja": "トリガーが入った瞬間の電圧を保ち、スルーで変化を滑らかにします。"
    },
    "panels": [
      {
        "id": "tzdm-sh-3u",
        "family": "TZDM",
        "u": 3,
        "hp": 3,
        "ports": [
          "J1",
          "J2",
          "J3"
        ],
        "controls": [
          "SW1",
          "RV1"
        ],
        "layout": {
          "id": "tzdm-sh-3u",
          "module": "tzdm-sh",
          "units": 3,
          "hp": 3,
          "w": 14.9,
          "h": 128.5,
          "screws": [
            [
              11.395,
              3
            ],
            [
              3.505,
              125.5
            ]
          ],
          "parts": [
            {
              "ref": "J1",
              "kind": "in",
              "name": "TRIG",
              "x": 7.45,
              "y": 17.07,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J2",
              "kind": "in",
              "name": "IN",
              "x": 7.45,
              "y": 41.1,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J3",
              "kind": "out",
              "name": "OUT",
              "x": 7.45,
              "y": 111.5,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "SW1",
              "kind": "button",
              "name": "SAMPLE",
              "x": 7.45,
              "y": 27.85,
              "bore": 4.3,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "RV1",
              "kind": "slider",
              "name": "SLEW",
              "x": 7.45,
              "y": 70.4,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": [
                3,
                38,
                1.5
              ]
            }
          ]
        },
        "points": [
          {
            "id": "tzdm-sh-3u/J1",
            "ref": "J1",
            "x": 50,
            "y": 13.284,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "TRIG"
            },
            "body": {
              "en": "A rising edge above the selected threshold samples IN. Adjust the threshold in Extended controls.",
              "ja": "しきい値を上向きに越える瞬間に IN を読みます。しきい値は拡張設定で変更できます。"
            }
          },
          {
            "id": "tzdm-sh-3u/J2",
            "ref": "J2",
            "x": 50,
            "y": 31.984,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "IN"
            },
            "body": {
              "en": "Patch noise here for a different voltage at each trigger.",
              "ja": "ノイズを入れるとトリガーごとに異なる電圧を取り出せます。"
            }
          },
          {
            "id": "tzdm-sh-3u/RV1",
            "ref": "RV1",
            "x": 50,
            "y": 54.786,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "SLEW"
            },
            "body": {
              "en": "Increase slew to turn abrupt voltage steps into glides.",
              "ja": "上げるほど段差がなだらかになり、次の電圧へ滑らかに移ります。"
            }
          },
          {
            "id": "tzdm-sh-3u/J3",
            "ref": "J3",
            "x": 50,
            "y": 86.77,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "OUT"
            },
            "body": {
              "en": "The captured voltage is held until the next trigger and smoothed by Slew.",
              "ja": "次のトリガーまで保った電圧を Slew でならして出力します。"
            }
          }
        ]
      }
    ],
    "markdown": {
      "en": "## Sample & Hold\nSample a signal on a rising trigger, hold it and smooth the changes with slew.\n\n### Patch tip\nFeed a slow clock to TRIG and noise to IN.",
      "ja": "## サンプル＆ホールド\nトリガーが入った瞬間の電圧を保ち、スルーで変化を滑らかにします。\n\n### パッチのヒント\nTRIG に遅いクロック、IN にノイズをつなぎます。"
    },
    "baseProperties": {
      "id": "instance ID within rack",
      "type": "module definition ID",
      "t": "model code",
      "panelId": "panel ID",
      "row": "row index",
      "hp": "left edge in HP",
      "alias": "display name",
      "color": "label color",
      "locked": "position lock",
      "muted": "mute",
      "p": "physical parameters by reference",
      "markdown": "localized notes",
      "properties": "user fields with own ID"
    },
    "extensions": [
      {
        "id": "tzdm.sh.threshold",
        "bind": "threshold",
        "label": {
          "en": "Trigger threshold",
          "ja": "トリガーのしきい値"
        },
        "default": 0.35,
        "type": "number",
        "min": 0.05,
        "max": 0.95,
        "step": 0.01,
        "unit": "%"
      },
      {
        "id": "audio.trim",
        "bind": "trim",
        "type": "number",
        "label": {
          "en": "Output trim",
          "ja": "出力補正"
        },
        "min": 0,
        "max": 1.5,
        "step": 0.01,
        "default": 1
      },
      {
        "id": "audio.invert",
        "bind": "invert",
        "type": "boolean",
        "label": {
          "en": "Invert polarity",
          "ja": "極性を反転"
        },
        "default": false
      }
    ],
    "routing": {
      "nodes": [
        {
          "id": "J1",
          "label": {
            "en": "TRIG"
          },
          "refs": [
            "J1"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J2",
          "label": {
            "en": "IN"
          },
          "refs": [
            "J2"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "SW1",
          "label": {
            "en": "Sample",
            "ja": "サンプル"
          },
          "refs": [
            "SW1"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "gate",
          "label": {
            "en": "Rising edge",
            "ja": "立ち上がり"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "signal",
          "label": {
            "en": "Signal",
            "ja": "入力信号"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "track",
          "label": {
            "en": "Track",
            "ja": "追従"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "hold",
          "label": {
            "en": "Sample & hold",
            "ja": "サンプル＆ホールド"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "RV1",
          "label": {
            "en": "Slew",
            "ja": "スルー"
          },
          "refs": [
            "RV1"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "J3",
          "label": {
            "en": "OUT"
          },
          "refs": [
            "J3"
          ],
          "role": "out",
          "color": "#54d9ba"
        }
      ],
      "edges": [
        [
          "J1",
          "gate"
        ],
        [
          "J2",
          "signal"
        ],
        [
          "SW1",
          "track"
        ],
        [
          "gate",
          "hold"
        ],
        [
          "signal",
          "hold"
        ],
        [
          "track",
          "hold"
        ],
        [
          "hold",
          "RV1"
        ],
        [
          "RV1",
          "J3"
        ]
      ],
      "description": {
        "en": "Feed a slow clock to TRIG and noise to IN.",
        "ja": "TRIG に遅いクロック、IN にノイズをつなぎます。"
      }
    },
    "ports": [
      {
        "ref": "J1",
        "dir": "in",
        "label": {
          "en": "TRIG"
        }
      },
      {
        "ref": "J2",
        "dir": "in",
        "label": {
          "en": "IN"
        }
      },
      {
        "ref": "J3",
        "dir": "out",
        "label": {
          "en": "OUT"
        }
      }
    ]
  },
  "AO": {
    "schemaVersion": 1,
    "id": "tzdm-ao",
    "name": {
      "en": "Attenuverter & Offset",
      "ja": "アッテヌバーターとオフセット"
    },
    "description": {
      "en": "Scale and invert a signal before applying a constant bias. A second input adds a changing offset.",
      "ja": "信号の振幅、極性と基準電圧を調整して、変調の範囲を決めます。"
    },
    "panels": [
      {
        "id": "tzdm-ao-3u",
        "family": "TZDM",
        "u": 3,
        "hp": 4,
        "ports": [
          "J1",
          "J2",
          "J3"
        ],
        "controls": [
          "RV1",
          "RV2"
        ],
        "layout": {
          "id": "tzdm-ao-3u",
          "module": "tzdm-ao",
          "units": 3,
          "hp": 4,
          "w": 20,
          "h": 128.5,
          "screws": [
            [
              16.495,
              3
            ],
            [
              3.505,
              125.5
            ]
          ],
          "parts": [
            {
              "ref": "RV1",
              "kind": "knob",
              "name": "ATTEN",
              "x": 10,
              "y": 20,
              "bore": 6.8,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "RV2",
              "kind": "knob",
              "name": "OFFSET",
              "x": 10,
              "y": 42,
              "bore": 6.8,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "H3",
              "kind": "post",
              "name": "",
              "x": 10,
              "y": 31.45,
              "bore": 3.4,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J1",
              "kind": "in",
              "name": "IN",
              "x": 10,
              "y": 64,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J2",
              "kind": "in",
              "name": "CV",
              "x": 10,
              "y": 84,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J3",
              "kind": "out",
              "name": "OUT",
              "x": 10,
              "y": 104,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "D9",
              "kind": "lamp",
              "name": "",
              "x": 10,
              "y": 73.4,
              "bore": 2.2,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "D14",
              "kind": "lamp",
              "name": "",
              "x": 10,
              "y": 93.4,
              "bore": 2.2,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "D19",
              "kind": "lamp",
              "name": "OUT",
              "x": 8,
              "y": 113.4,
              "bore": 2.2,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "D20",
              "kind": "lamp",
              "name": "CLIP",
              "x": 12,
              "y": 113.4,
              "bore": 2.2,
              "centred": false,
              "red": true,
              "window": []
            }
          ]
        },
        "points": [
          {
            "id": "tzdm-ao-3u/J1",
            "ref": "J1",
            "x": 50,
            "y": 49.805,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "IN"
            },
            "body": {
              "en": "Feed in a modulation signal to adjust its depth and direction.",
              "ja": "変調の深さや方向を変えたい信号を入力します。"
            }
          },
          {
            "id": "tzdm-ao-3u/RV1",
            "ref": "RV1",
            "x": 50,
            "y": 15.564,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "ATTEN"
            },
            "body": {
              "en": "Center removes the input. Left inverts it, right preserves its polarity.",
              "ja": "中央で入力はゼロ。左側では極性を反転し、右側ではそのまま通します。"
            }
          },
          {
            "id": "tzdm-ao-3u/RV2",
            "ref": "RV2",
            "x": 50,
            "y": 32.685,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "OFFSET"
            },
            "body": {
              "en": "Set the DC offset after scaling. With nothing patched this gives a steady voltage.",
              "ja": "増減した信号に一定の電圧を加えます。未接続なら一定の電圧源になります。"
            }
          },
          {
            "id": "tzdm-ao-3u/J3",
            "ref": "J3",
            "x": 50,
            "y": 80.934,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "OUT"
            },
            "body": {
              "en": "Combines the scaled input, offset and CV. Send the result to a control jack.",
              "ja": "調整後の入力、オフセット、CV を加えた出力です。変調したい端子へ送ります。"
            }
          }
        ]
      },
      {
        "id": "tzdm-ao-1u",
        "family": "TZDM",
        "u": 1,
        "hp": 14,
        "ports": [
          "J1",
          "J2",
          "J3"
        ],
        "controls": [
          "RV1",
          "RV2"
        ],
        "layout": {
          "id": "tzdm-ao-1u",
          "module": "tzdm-ao",
          "units": 1,
          "hp": 14,
          "w": 70.8,
          "h": 39.65,
          "screws": [
            [
              64.755,
              3
            ],
            [
              6.045,
              36.65
            ]
          ],
          "parts": [
            {
              "ref": "J1",
              "kind": "in",
              "name": "IN",
              "x": 9.5,
              "y": 14.608,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J2",
              "kind": "in",
              "name": "CV",
              "x": 9.5,
              "y": 25.042,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J3",
              "kind": "out",
              "name": "OUT",
              "x": 64.2,
              "y": 19.5,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "RV1",
              "kind": "knob",
              "name": "ATTEN",
              "x": 27.6,
              "y": 19.5,
              "bore": 6.8,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "RV2",
              "kind": "knob",
              "name": "OFFSET",
              "x": 47.6,
              "y": 19.5,
              "bore": 6.8,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "D9",
              "kind": "lamp",
              "name": "",
              "x": 17.4,
              "y": 11.6,
              "bore": 2.2,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "D14",
              "kind": "lamp",
              "name": "",
              "x": 17.4,
              "y": 28.9,
              "bore": 2.2,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "D19",
              "kind": "lamp",
              "name": "LVL",
              "x": 62.2,
              "y": 28.6,
              "bore": 2.2,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "D20",
              "kind": "lamp",
              "name": "CLIP",
              "x": 66.2,
              "y": 28.6,
              "bore": 2.2,
              "centred": false,
              "red": true,
              "window": []
            }
          ]
        },
        "points": [
          {
            "id": "tzdm-ao-1u/J1",
            "ref": "J1",
            "x": 13.418,
            "y": 36.842,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "IN"
            },
            "body": {
              "en": "Feed in a modulation signal to adjust its depth and direction.",
              "ja": "変調の深さや方向を変えたい信号を入力します。"
            }
          },
          {
            "id": "tzdm-ao-1u/RV1",
            "ref": "RV1",
            "x": 38.983,
            "y": 49.18,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "ATTEN"
            },
            "body": {
              "en": "Center removes the input. Left inverts it, right preserves its polarity.",
              "ja": "中央で入力はゼロ。左側では極性を反転し、右側ではそのまま通します。"
            }
          },
          {
            "id": "tzdm-ao-1u/RV2",
            "ref": "RV2",
            "x": 67.232,
            "y": 49.18,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "OFFSET"
            },
            "body": {
              "en": "Set the DC offset after scaling. With nothing patched this gives a steady voltage.",
              "ja": "増減した信号に一定の電圧を加えます。未接続なら一定の電圧源になります。"
            }
          },
          {
            "id": "tzdm-ao-1u/J3",
            "ref": "J3",
            "x": 90.678,
            "y": 49.18,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "OUT"
            },
            "body": {
              "en": "Combines the scaled input, offset and CV. Send the result to a control jack.",
              "ja": "調整後の入力、オフセット、CV を加えた出力です。変調したい端子へ送ります。"
            }
          }
        ]
      }
    ],
    "markdown": {
      "en": "## Attenuverter & Offset\nScale and invert a signal before applying a constant bias. A second input adds a changing offset.\n\n### Patch tip\nCenter the attenuverter to hear the offset alone.",
      "ja": "## アッテヌバーターとオフセット\n信号の振幅、極性と基準電圧を調整して、変調の範囲を決めます。\n\n### パッチのヒント\nATTEN を中央に合わせるとオフセットだけが残ります。"
    },
    "baseProperties": {
      "id": "instance ID within rack",
      "type": "module definition ID",
      "t": "model code",
      "panelId": "panel ID",
      "row": "row index",
      "hp": "left edge in HP",
      "alias": "display name",
      "color": "label color",
      "locked": "position lock",
      "muted": "mute",
      "p": "physical parameters by reference",
      "markdown": "localized notes",
      "properties": "user fields with own ID"
    },
    "extensions": [
      {
        "id": "audio.trim",
        "bind": "trim",
        "type": "number",
        "label": {
          "en": "Output trim",
          "ja": "出力補正"
        },
        "min": 0,
        "max": 1.5,
        "step": 0.01,
        "default": 1
      },
      {
        "id": "audio.invert",
        "bind": "invert",
        "type": "boolean",
        "label": {
          "en": "Invert polarity",
          "ja": "極性を反転"
        },
        "default": false
      }
    ],
    "routing": {
      "nodes": [
        {
          "id": "J1",
          "label": {
            "en": "IN"
          },
          "refs": [
            "J1"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J2",
          "label": {
            "en": "CV"
          },
          "refs": [
            "J2"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "RV1",
          "label": {
            "en": "Attenuvert",
            "ja": "減衰 / 反転"
          },
          "refs": [
            "RV1"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "RV2",
          "label": {
            "en": "Offset",
            "ja": "オフセット"
          },
          "refs": [
            "RV2"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "plus",
          "label": {
            "en": "Sum",
            "ja": "加算"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "J3",
          "label": {
            "en": "OUT"
          },
          "refs": [
            "J3"
          ],
          "role": "out",
          "color": "#54d9ba"
        }
      ],
      "edges": [
        [
          "J1",
          "RV1"
        ],
        [
          "J2",
          "RV2"
        ],
        [
          "RV1",
          "plus"
        ],
        [
          "RV2",
          "plus"
        ],
        [
          "plus",
          "J3"
        ]
      ],
      "description": {
        "en": "Center the attenuverter to hear the offset alone.",
        "ja": "ATTEN を中央に合わせるとオフセットだけが残ります。"
      }
    },
    "ports": [
      {
        "ref": "J1",
        "dir": "in",
        "label": {
          "en": "IN"
        }
      },
      {
        "ref": "J2",
        "dir": "in",
        "label": {
          "en": "CV"
        }
      },
      {
        "ref": "J3",
        "dir": "out",
        "label": {
          "en": "OUT"
        }
      }
    ]
  },
  "P-MULT": {
    "schemaVersion": 1,
    "id": "tzdm-p-mult",
    "name": {
      "en": "Passive Multiple",
      "ja": "パッシブ・マルチプル"
    },
    "description": {
      "en": "The Web model treats the first jack in each passive bank as the source. The remaining jacks distribute the signal.",
      "ja": "給電なしで信号を分岐します。ゲートやクロックの分配に。"
    },
    "panels": [
      {
        "id": "tzdm-p-mult-3u",
        "family": "TZDM",
        "u": 3,
        "hp": 2,
        "ports": [
          "J1",
          "J5",
          "J2",
          "J3",
          "J4",
          "J6",
          "J7",
          "J8"
        ],
        "controls": [],
        "layout": {
          "id": "tzdm-p-mult-3u",
          "module": "tzdm-p-mult",
          "units": 3,
          "hp": 2,
          "w": 9.8,
          "h": 128.5,
          "screws": [
            [
              6.295,
              3
            ],
            [
              3.505,
              125.5
            ]
          ],
          "parts": [
            {
              "ref": "J1",
              "kind": "link",
              "name": "",
              "x": 4.9,
              "y": 17.07,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J2",
              "kind": "link",
              "name": "",
              "x": 4.9,
              "y": 30.75,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J3",
              "kind": "link",
              "name": "",
              "x": 4.9,
              "y": 44.43,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J4",
              "kind": "link",
              "name": "",
              "x": 4.9,
              "y": 58.11,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J5",
              "kind": "link",
              "name": "",
              "x": 4.9,
              "y": 71.79,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J6",
              "kind": "link",
              "name": "",
              "x": 4.9,
              "y": 85.47,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J7",
              "kind": "link",
              "name": "",
              "x": 4.9,
              "y": 99.15,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J8",
              "kind": "link",
              "name": "",
              "x": 4.9,
              "y": 112.83,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            }
          ]
        },
        "points": [
          {
            "id": "tzdm-p-mult-3u/J1",
            "ref": "J1",
            "x": 50,
            "y": 13.284,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "J1"
            },
            "body": {
              "en": "In this Web model the first jack is the source for bank A.",
              "ja": "この Web モデルは先頭の端子を A 系統の入力として扱います。"
            }
          },
          {
            "id": "tzdm-p-mult-3u/J2",
            "ref": "J2",
            "x": 50,
            "y": 23.93,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "J2"
            },
            "body": {
              "en": "The first copy can distribute a gate to an envelope.",
              "ja": "ゲートの分配先の一つです。エンベロープなどに送れます。"
            }
          },
          {
            "id": "tzdm-p-mult-3u/J3",
            "ref": "J3",
            "x": 50,
            "y": 34.576,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "J3"
            },
            "body": {
              "en": "Carries the same voltage as J2. The Web model does not simulate loading.",
              "ja": "J2 と同じ信号です。Web 版では負荷による電圧変化を省略しています。"
            }
          },
          {
            "id": "tzdm-p-mult-3u/J4",
            "ref": "J4",
            "x": 50,
            "y": 45.222,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "J4"
            },
            "body": {
              "en": "The last tap of the first bank. On 1U this is the final jack.",
              "ja": "最初の系統の3つ目の分岐です。1U ではここが最後の端子です。"
            }
          }
        ]
      },
      {
        "id": "tzdm-p-mult-1u",
        "family": "TZDM",
        "u": 1,
        "hp": 5,
        "ports": [
          "J1",
          "J2",
          "J3",
          "J4"
        ],
        "controls": [],
        "layout": {
          "id": "tzdm-p-mult-1u",
          "module": "tzdm-p-mult",
          "units": 1,
          "hp": 5,
          "w": 25,
          "h": 39.65,
          "screws": [
            [
              21.495,
              3
            ],
            [
              3.505,
              36.65
            ]
          ],
          "parts": [
            {
              "ref": "J1",
              "kind": "link",
              "name": "",
              "x": 6.4,
              "y": 13.775,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J2",
              "kind": "link",
              "name": "",
              "x": 18.6,
              "y": 15.875,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J3",
              "kind": "link",
              "name": "",
              "x": 6.4,
              "y": 23.775,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J4",
              "kind": "link",
              "name": "",
              "x": 18.6,
              "y": 25.875,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            }
          ]
        },
        "points": [
          {
            "id": "tzdm-p-mult-1u/J1",
            "ref": "J1",
            "x": 25.6,
            "y": 34.741,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "J1"
            },
            "body": {
              "en": "In this Web model the first jack is the source for bank A.",
              "ja": "この Web モデルは先頭の端子を A 系統の入力として扱います。"
            }
          },
          {
            "id": "tzdm-p-mult-1u/J2",
            "ref": "J2",
            "x": 74.4,
            "y": 40.038,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "J2"
            },
            "body": {
              "en": "The first copy can distribute a gate to an envelope.",
              "ja": "ゲートの分配先の一つです。エンベロープなどに送れます。"
            }
          },
          {
            "id": "tzdm-p-mult-1u/J3",
            "ref": "J3",
            "x": 25.6,
            "y": 59.962,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "J3"
            },
            "body": {
              "en": "Carries the same voltage as J2. The Web model does not simulate loading.",
              "ja": "J2 と同じ信号です。Web 版では負荷による電圧変化を省略しています。"
            }
          },
          {
            "id": "tzdm-p-mult-1u/J4",
            "ref": "J4",
            "x": 74.4,
            "y": 65.259,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "J4"
            },
            "body": {
              "en": "The last tap of the first bank. On 1U this is the final jack.",
              "ja": "最初の系統の3つ目の分岐です。1U ではここが最後の端子です。"
            }
          }
        ],
        "routing": {
          "nodes": [
            {
              "id": "J1",
              "label": {
                "en": "IN"
              },
              "refs": [
                "J1"
              ],
              "role": "in",
              "color": "#73baff",
              "x": 56,
              "y": 10,
              "w": 208,
              "h": 36
            },
            {
              "id": "bank0",
              "label": {
                "en": "Passive bus",
                "ja": "パッシブ分配"
              },
              "refs": [],
              "role": "process",
              "color": "#b49bff",
              "x": 56,
              "y": 74,
              "w": 208,
              "h": 36
            },
            {
              "id": "J2",
              "label": {
                "en": "A1"
              },
              "refs": [
                "J2"
              ],
              "role": "out",
              "color": "#54d9ba",
              "x": 6,
              "y": 138,
              "w": 94.66666666666667,
              "h": 36
            },
            {
              "id": "J3",
              "label": {
                "en": "A2"
              },
              "refs": [
                "J3"
              ],
              "role": "out",
              "color": "#54d9ba",
              "x": 112.66666666666666,
              "y": 138,
              "w": 94.66666666666667,
              "h": 36
            },
            {
              "id": "J4",
              "label": {
                "en": "A3"
              },
              "refs": [
                "J4"
              ],
              "role": "out",
              "color": "#54d9ba",
              "x": 219.33333333333334,
              "y": 138,
              "w": 94.66666666666667,
              "h": 36
            }
          ],
          "edges": [
            [
              "bank0",
              "J2"
            ],
            [
              "bank0",
              "J3"
            ],
            [
              "bank0",
              "J4"
            ],
            [
              "J1",
              "bank0"
            ]
          ],
          "conditional": [],
          "width": 320,
          "height": 184,
          "description": {
            "en": "This panel has a single bank. Its input is sent to three jacks.",
            "ja": "このパネルは1系統です。入力を3つの端子に分配します。"
          }
        }
      }
    ],
    "markdown": {
      "en": "## Passive Multiple\nThe Web model treats the first jack in each passive bank as the source. The remaining jacks distribute the signal.\n\n### Patch tip\nUse one bank for a clock and another for a reset signal.",
      "ja": "## パッシブ・マルチプル\n給電なしで信号を分岐します。ゲートやクロックの分配に。\n\n### パッチのヒント\n一方でクロック、もう一方でリセットを分配できます。"
    },
    "baseProperties": {
      "id": "instance ID within rack",
      "type": "module definition ID",
      "t": "model code",
      "panelId": "panel ID",
      "row": "row index",
      "hp": "left edge in HP",
      "alias": "display name",
      "color": "label color",
      "locked": "position lock",
      "muted": "mute",
      "p": "physical parameters by reference",
      "markdown": "localized notes",
      "properties": "user fields with own ID"
    },
    "extensions": [
      {
        "id": "audio.trim",
        "bind": "trim",
        "type": "number",
        "label": {
          "en": "Output trim",
          "ja": "出力補正"
        },
        "min": 0,
        "max": 1.5,
        "step": 0.01,
        "default": 1
      },
      {
        "id": "audio.invert",
        "bind": "invert",
        "type": "boolean",
        "label": {
          "en": "Invert polarity",
          "ja": "極性を反転"
        },
        "default": false
      }
    ],
    "routing": {
      "nodes": [
        {
          "id": "J1",
          "label": {
            "en": "IN A"
          },
          "refs": [
            "J1"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J5",
          "label": {
            "en": "IN B"
          },
          "refs": [
            "J5"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "bank0",
          "label": {
            "en": "Passive bus",
            "ja": "パッシブ分配"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "bank1",
          "label": {
            "en": "Passive bus",
            "ja": "パッシブ分配"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "J2",
          "label": {
            "en": "A1"
          },
          "refs": [
            "J2"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J3",
          "label": {
            "en": "A2"
          },
          "refs": [
            "J3"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J4",
          "label": {
            "en": "A3"
          },
          "refs": [
            "J4"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J6",
          "label": {
            "en": "B1"
          },
          "refs": [
            "J6"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J7",
          "label": {
            "en": "B2"
          },
          "refs": [
            "J7"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J8",
          "label": {
            "en": "B3"
          },
          "refs": [
            "J8"
          ],
          "role": "out",
          "color": "#54d9ba"
        }
      ],
      "edges": [
        [
          "bank0",
          "J2"
        ],
        [
          "bank0",
          "J3"
        ],
        [
          "bank0",
          "J4"
        ],
        [
          "bank1",
          "J6"
        ],
        [
          "bank1",
          "J7"
        ],
        [
          "bank1",
          "J8"
        ],
        [
          "J1",
          "bank0"
        ],
        [
          "J5",
          "bank1"
        ]
      ],
      "description": {
        "en": "Use one bank for a clock and another for a reset signal.",
        "ja": "一方でクロック、もう一方でリセットを分配できます。"
      }
    },
    "ports": [
      {
        "ref": "J1",
        "dir": "in",
        "label": {
          "en": "J1"
        }
      },
      {
        "ref": "J5",
        "dir": "in",
        "label": {
          "en": "J5"
        }
      },
      {
        "ref": "J2",
        "dir": "out",
        "label": {
          "en": "J2"
        }
      },
      {
        "ref": "J3",
        "dir": "out",
        "label": {
          "en": "J3"
        }
      },
      {
        "ref": "J4",
        "dir": "out",
        "label": {
          "en": "J4"
        }
      },
      {
        "ref": "J6",
        "dir": "out",
        "label": {
          "en": "J6"
        }
      },
      {
        "ref": "J7",
        "dir": "out",
        "label": {
          "en": "J7"
        }
      },
      {
        "ref": "J8",
        "dir": "out",
        "label": {
          "en": "J8"
        }
      }
    ]
  },
  "AB": {
    "schemaVersion": 1,
    "id": "tzdm-ab",
    "name": {
      "en": "A/B Switch",
      "ja": "A/Bスイッチ"
    },
    "description": {
      "en": "Select either input A or B for each output. The 1U panel has one switch and the 3U panel has two.",
      "ja": "A と B の入力をトグルで選択。3U では2系統を別々に切り替えられます。"
    },
    "panels": [
      {
        "id": "tzdm-ab-3u",
        "family": "TZDM",
        "u": 3,
        "hp": 3,
        "ports": [
          "J1",
          "J2",
          "J4",
          "J5",
          "J3",
          "J6"
        ],
        "controls": [
          "SW1",
          "SW2"
        ],
        "layout": {
          "id": "tzdm-ab-3u",
          "module": "tzdm-ab",
          "units": 3,
          "hp": 3,
          "w": 14.9,
          "h": 128.5,
          "screws": [
            [
              11.395,
              3
            ],
            [
              3.505,
              125.5
            ]
          ],
          "parts": [
            {
              "ref": "J1",
              "kind": "in",
              "name": "IN A",
              "x": 4.8,
              "y": 17.07,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J2",
              "kind": "in",
              "name": "IN B",
              "x": 4.8,
              "y": 44.44,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J3",
              "kind": "out",
              "name": "OUT",
              "x": 4.8,
              "y": 58.12,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J4",
              "kind": "in",
              "name": "IN A",
              "x": 4.8,
              "y": 71.8,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J5",
              "kind": "in",
              "name": "IN B",
              "x": 4.8,
              "y": 99.17,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J6",
              "kind": "out",
              "name": "OUT",
              "x": 4.8,
              "y": 112.85,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "SW1",
              "kind": "toggle",
              "name": "",
              "x": 4.8,
              "y": 30.06,
              "bore": 5.8,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "SW2",
              "kind": "toggle",
              "name": "",
              "x": 4.8,
              "y": 84.79,
              "bore": 5.8,
              "centred": false,
              "red": false,
              "window": []
            }
          ]
        },
        "points": [
          {
            "id": "tzdm-ab-3u/J1",
            "ref": "J1",
            "x": 32.215,
            "y": 13.284,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "IN A"
            },
            "body": {
              "en": "A is selected at the first switch position. Try a low-pass signal here.",
              "ja": "スイッチの A 側で選ばれる入力です。ローパス出力などをつなぎます。"
            }
          },
          {
            "id": "tzdm-ab-3u/J2",
            "ref": "J2",
            "x": 32.215,
            "y": 34.584,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "IN B"
            },
            "body": {
              "en": "Connect an alternative source, such as the high-pass output.",
              "ja": "切り替え先の信号です。ハイパス出力などを入れてみてください。"
            }
          },
          {
            "id": "tzdm-ab-3u/SW1",
            "ref": "SW1",
            "x": 32.215,
            "y": 23.393,
            "category": "mode",
            "color": "#b49bff",
            "label": {
              "en": "A / B 1"
            },
            "body": {
              "en": "Choose A or B without moving either cable. The 3U panel has another independent switch.",
              "ja": "配線を保ったまま A と B を切り替えます。3U には独立した2組目があります。"
            }
          },
          {
            "id": "tzdm-ab-3u/J3",
            "ref": "J3",
            "x": 32.215,
            "y": 45.23,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "OUT"
            },
            "body": {
              "en": "The selected signal leaves here. Route it to a mixer to compare sources.",
              "ja": "選択中の信号が出ます。ミキサーを通して2つの入力を聴き比べられます。"
            }
          }
        ]
      },
      {
        "id": "tzdm-ab-1u",
        "family": "TZDM",
        "u": 1,
        "hp": 6,
        "ports": [
          "J1",
          "J2",
          "J3"
        ],
        "controls": [
          "SW1"
        ],
        "layout": {
          "id": "tzdm-ab-1u",
          "module": "tzdm-ab",
          "units": 1,
          "hp": 6,
          "w": 30,
          "h": 39.65,
          "screws": [
            [
              23.955,
              3
            ],
            [
              6.045,
              36.65
            ]
          ],
          "parts": [
            {
              "ref": "J1",
              "kind": "in",
              "name": "IN A",
              "x": 12.9,
              "y": 13.8,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J2",
              "kind": "in",
              "name": "IN B",
              "x": 6.4,
              "y": 25.23,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J3",
              "kind": "out",
              "name": "OUT",
              "x": 18.8,
              "y": 23.45,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "SW1",
              "kind": "toggle",
              "name": "",
              "x": 4,
              "y": 13.53,
              "bore": 5.8,
              "centred": false,
              "red": false,
              "window": []
            }
          ]
        },
        "points": [
          {
            "id": "tzdm-ab-1u/J1",
            "ref": "J1",
            "x": 43,
            "y": 34.805,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "IN A"
            },
            "body": {
              "en": "A is selected at the first switch position. Try a low-pass signal here.",
              "ja": "スイッチの A 側で選ばれる入力です。ローパス出力などをつなぎます。"
            }
          },
          {
            "id": "tzdm-ab-1u/J2",
            "ref": "J2",
            "x": 21.333,
            "y": 63.632,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "IN B"
            },
            "body": {
              "en": "Connect an alternative source, such as the high-pass output.",
              "ja": "切り替え先の信号です。ハイパス出力などを入れてみてください。"
            }
          },
          {
            "id": "tzdm-ab-1u/SW1",
            "ref": "SW1",
            "x": 13.333,
            "y": 34.124,
            "category": "mode",
            "color": "#b49bff",
            "label": {
              "en": "A / B 1"
            },
            "body": {
              "en": "Choose A or B without moving either cable. The 3U panel has another independent switch.",
              "ja": "配線を保ったまま A と B を切り替えます。3U には独立した2組目があります。"
            }
          },
          {
            "id": "tzdm-ab-1u/J3",
            "ref": "J3",
            "x": 62.667,
            "y": 59.142,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "OUT"
            },
            "body": {
              "en": "The selected signal leaves here. Route it to a mixer to compare sources.",
              "ja": "選択中の信号が出ます。ミキサーを通して2つの入力を聴き比べられます。"
            }
          }
        ],
        "routing": {
          "nodes": [
            {
              "id": "J1",
              "label": {
                "en": "A1"
              },
              "refs": [
                "J1"
              ],
              "role": "in",
              "color": "#73baff",
              "x": 6,
              "y": 10,
              "w": 148,
              "h": 36
            },
            {
              "id": "J2",
              "label": {
                "en": "B1"
              },
              "refs": [
                "J2"
              ],
              "role": "in",
              "color": "#73baff",
              "x": 166,
              "y": 10,
              "w": 148,
              "h": 36
            },
            {
              "id": "SW1",
              "label": {
                "en": "A / B 1"
              },
              "refs": [
                "SW1"
              ],
              "role": "control",
              "color": "#ff8b4d",
              "x": 56,
              "y": 74,
              "w": 208,
              "h": 36
            },
            {
              "id": "J3",
              "label": {
                "en": "OUT 1"
              },
              "refs": [
                "J3"
              ],
              "role": "out",
              "color": "#54d9ba",
              "x": 56,
              "y": 138,
              "w": 208,
              "h": 36
            }
          ],
          "edges": [
            [
              "J1",
              "SW1"
            ],
            [
              "J2",
              "SW1"
            ],
            [
              "SW1",
              "J3"
            ]
          ],
          "conditional": [],
          "width": 320,
          "height": 184,
          "description": {
            "en": "Use two waveforms as alternate sources.",
            "ja": "2つの波形を切り替えて使います。"
          }
        }
      }
    ],
    "markdown": {
      "en": "## A/B Switch\nSelect either input A or B for each output. The 1U panel has one switch and the 3U panel has two.\n\n### Patch tip\nUse two waveforms as alternate sources.",
      "ja": "## A/Bスイッチ\nA と B の入力をトグルで選択。3U では2系統を別々に切り替えられます。\n\n### パッチのヒント\n2つの波形を切り替えて使います。"
    },
    "baseProperties": {
      "id": "instance ID within rack",
      "type": "module definition ID",
      "t": "model code",
      "panelId": "panel ID",
      "row": "row index",
      "hp": "left edge in HP",
      "alias": "display name",
      "color": "label color",
      "locked": "position lock",
      "muted": "mute",
      "p": "physical parameters by reference",
      "markdown": "localized notes",
      "properties": "user fields with own ID"
    },
    "extensions": [
      {
        "id": "audio.trim",
        "bind": "trim",
        "type": "number",
        "label": {
          "en": "Output trim",
          "ja": "出力補正"
        },
        "min": 0,
        "max": 1.5,
        "step": 0.01,
        "default": 1
      },
      {
        "id": "audio.invert",
        "bind": "invert",
        "type": "boolean",
        "label": {
          "en": "Invert polarity",
          "ja": "極性を反転"
        },
        "default": false
      }
    ],
    "routing": {
      "nodes": [
        {
          "id": "J1",
          "label": {
            "en": "A1"
          },
          "refs": [
            "J1"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J2",
          "label": {
            "en": "B1"
          },
          "refs": [
            "J2"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J4",
          "label": {
            "en": "A2"
          },
          "refs": [
            "J4"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J5",
          "label": {
            "en": "B2"
          },
          "refs": [
            "J5"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "SW1",
          "label": {
            "en": "A / B 1"
          },
          "refs": [
            "SW1"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "SW2",
          "label": {
            "en": "A / B 2"
          },
          "refs": [
            "SW2"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "J3",
          "label": {
            "en": "OUT 1"
          },
          "refs": [
            "J3"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J6",
          "label": {
            "en": "OUT 2"
          },
          "refs": [
            "J6"
          ],
          "role": "out",
          "color": "#54d9ba"
        }
      ],
      "edges": [
        [
          "J1",
          "SW1"
        ],
        [
          "J2",
          "SW1"
        ],
        [
          "J4",
          "SW2"
        ],
        [
          "J5",
          "SW2"
        ],
        [
          "SW1",
          "J3"
        ],
        [
          "SW2",
          "J6"
        ]
      ],
      "description": {
        "en": "Use two waveforms as alternate sources.",
        "ja": "2つの波形を切り替えて使います。"
      }
    },
    "ports": [
      {
        "ref": "J1",
        "dir": "in",
        "label": {
          "en": "IN A"
        }
      },
      {
        "ref": "J2",
        "dir": "in",
        "label": {
          "en": "IN B"
        }
      },
      {
        "ref": "J4",
        "dir": "in",
        "label": {
          "en": "IN A"
        }
      },
      {
        "ref": "J5",
        "dir": "in",
        "label": {
          "en": "IN B"
        }
      },
      {
        "ref": "J3",
        "dir": "out",
        "label": {
          "en": "OUT"
        }
      },
      {
        "ref": "J6",
        "dir": "out",
        "label": {
          "en": "OUT"
        }
      }
    ]
  },
  "MIX5": {
    "schemaVersion": 1,
    "id": "tzdm-mix5",
    "name": {
      "en": "Five-input Mixer",
      "ja": "5入力ミキサー"
    },
    "description": {
      "en": "Five bipolar channel gains feed one master level. A centered gain silences that channel.",
      "ja": "正負を切り替えられる5つの入力をまとめ、LEVEL で全体を調整します。"
    },
    "panels": [
      {
        "id": "tzdm-mix5-3u",
        "family": "TZDM",
        "u": 3,
        "hp": 6,
        "ports": [
          "J1",
          "J2",
          "J3",
          "J4",
          "J5",
          "J6"
        ],
        "controls": [
          "RV1",
          "RV2",
          "RV3",
          "RV4",
          "RV5",
          "RV6"
        ],
        "layout": {
          "id": "tzdm-mix5-3u",
          "module": "tzdm-mix5",
          "units": 3,
          "hp": 6,
          "w": 30,
          "h": 128.5,
          "screws": [
            [
              23.955,
              3
            ],
            [
              6.045,
              125.5
            ]
          ],
          "parts": [
            {
              "ref": "J1",
              "kind": "in",
              "name": "IN 1",
              "x": 6.35,
              "y": 17.55,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J2",
              "kind": "in",
              "name": "IN 2",
              "x": 6.35,
              "y": 34.05,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J3",
              "kind": "in",
              "name": "IN 3",
              "x": 6.35,
              "y": 50.55,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J4",
              "kind": "in",
              "name": "IN 4",
              "x": 6.35,
              "y": 67.05,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J5",
              "kind": "in",
              "name": "IN 5",
              "x": 6.35,
              "y": 83.55,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J6",
              "kind": "out",
              "name": "OUT",
              "x": 6.35,
              "y": 100.05,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "RV1",
              "kind": "knob",
              "name": "MIX 1",
              "x": 22.75,
              "y": 17.55,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "RV2",
              "kind": "knob",
              "name": "MIX 2",
              "x": 22.75,
              "y": 34.05,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "RV3",
              "kind": "knob",
              "name": "MIX 3",
              "x": 22.75,
              "y": 50.55,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "RV4",
              "kind": "knob",
              "name": "MIX 4",
              "x": 22.75,
              "y": 67.05,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "RV5",
              "kind": "knob",
              "name": "MIX 5",
              "x": 22.75,
              "y": 83.55,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "RV6",
              "kind": "knob",
              "name": "LEVEL",
              "x": 22.75,
              "y": 100.05,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "D3",
              "kind": "lamp",
              "name": "CLIP",
              "x": 14,
              "y": 99.85,
              "bore": 3.4,
              "centred": false,
              "red": true,
              "window": []
            }
          ]
        },
        "points": [
          {
            "id": "tzdm-mix5-3u/J1",
            "ref": "J1",
            "x": 21.167,
            "y": 13.658,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "IN 1"
            },
            "body": {
              "en": "The first of five input channels with bipolar gain.",
              "ja": "正負のゲインを設定できる5入力のうちの1番です。"
            }
          },
          {
            "id": "tzdm-mix5-3u/RV1",
            "ref": "RV1",
            "x": 75.833,
            "y": 13.658,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "MIX 1"
            },
            "body": {
              "en": "Center silences channel 1. Turning left adds its inverted signal.",
              "ja": "中央でチャンネル1を消音し、左へ回すと反転してミックスします。"
            }
          },
          {
            "id": "tzdm-mix5-3u/RV6",
            "ref": "RV6",
            "x": 75.833,
            "y": 77.86,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "LEVEL"
            },
            "body": {
              "en": "Adjust all five signals together after summing them.",
              "ja": "5つの入力を合成したあとの全体レベルを調整します。"
            }
          },
          {
            "id": "tzdm-mix5-3u/J6",
            "ref": "J6",
            "x": 21.167,
            "y": 77.86,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "OUT"
            },
            "body": {
              "en": "The sum passes through an optional soft clipper in the Web version.",
              "ja": "Web 版では、合成後の信号にソフトクリップをかけるかどうかを選べます。"
            }
          }
        ]
      }
    ],
    "markdown": {
      "en": "## Five-input Mixer\nFive bipolar channel gains feed one master level. A centered gain silences that channel.\n\n### Patch tip\nTry subtracting a duplicate voltage from the original.",
      "ja": "## 5入力ミキサー\n正負を切り替えられる5つの入力をまとめ、LEVEL で全体を調整します。\n\n### パッチのヒント\n同じ電圧を逆極性で加えてみてください。"
    },
    "baseProperties": {
      "id": "instance ID within rack",
      "type": "module definition ID",
      "t": "model code",
      "panelId": "panel ID",
      "row": "row index",
      "hp": "left edge in HP",
      "alias": "display name",
      "color": "label color",
      "locked": "position lock",
      "muted": "mute",
      "p": "physical parameters by reference",
      "markdown": "localized notes",
      "properties": "user fields with own ID"
    },
    "extensions": [
      {
        "id": "tzdm.mix5.limitMix",
        "bind": "limitMix",
        "label": {
          "en": "Soft clip",
          "ja": "ソフトクリップ"
        },
        "default": true,
        "type": "boolean"
      },
      {
        "id": "audio.trim",
        "bind": "trim",
        "type": "number",
        "label": {
          "en": "Output trim",
          "ja": "出力補正"
        },
        "min": 0,
        "max": 1.5,
        "step": 0.01,
        "default": 1
      },
      {
        "id": "audio.invert",
        "bind": "invert",
        "type": "boolean",
        "label": {
          "en": "Invert polarity",
          "ja": "極性を反転"
        },
        "default": false
      }
    ],
    "routing": {
      "nodes": [
        {
          "id": "J1",
          "label": {
            "en": "IN 1"
          },
          "refs": [
            "J1"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J2",
          "label": {
            "en": "IN 2"
          },
          "refs": [
            "J2"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J3",
          "label": {
            "en": "IN 3"
          },
          "refs": [
            "J3"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J4",
          "label": {
            "en": "IN 4"
          },
          "refs": [
            "J4"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J5",
          "label": {
            "en": "IN 5"
          },
          "refs": [
            "J5"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "RV1",
          "label": {
            "en": "± 1"
          },
          "refs": [
            "RV1"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "RV2",
          "label": {
            "en": "± 2"
          },
          "refs": [
            "RV2"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "RV3",
          "label": {
            "en": "± 3"
          },
          "refs": [
            "RV3"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "RV4",
          "label": {
            "en": "± 4"
          },
          "refs": [
            "RV4"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "RV5",
          "label": {
            "en": "± 5"
          },
          "refs": [
            "RV5"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "sum",
          "label": {
            "en": "Sum",
            "ja": "加算"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "RV6",
          "label": {
            "en": "Master",
            "ja": "マスター"
          },
          "refs": [
            "RV6"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "J6",
          "label": {
            "en": "OUT"
          },
          "refs": [
            "J6"
          ],
          "role": "out",
          "color": "#54d9ba"
        }
      ],
      "edges": [
        [
          "J1",
          "RV1"
        ],
        [
          "J2",
          "RV2"
        ],
        [
          "J3",
          "RV3"
        ],
        [
          "J4",
          "RV4"
        ],
        [
          "J5",
          "RV5"
        ],
        [
          "RV1",
          "sum"
        ],
        [
          "RV2",
          "sum"
        ],
        [
          "RV3",
          "sum"
        ],
        [
          "RV4",
          "sum"
        ],
        [
          "RV5",
          "sum"
        ],
        [
          "sum",
          "RV6"
        ],
        [
          "RV6",
          "J6"
        ]
      ],
      "description": {
        "en": "Try subtracting a duplicate voltage from the original.",
        "ja": "同じ電圧を逆極性で加えてみてください。"
      }
    },
    "ports": [
      {
        "ref": "J1",
        "dir": "in",
        "label": {
          "en": "IN 1"
        }
      },
      {
        "ref": "J2",
        "dir": "in",
        "label": {
          "en": "IN 2"
        }
      },
      {
        "ref": "J3",
        "dir": "in",
        "label": {
          "en": "IN 3"
        }
      },
      {
        "ref": "J4",
        "dir": "in",
        "label": {
          "en": "IN 4"
        }
      },
      {
        "ref": "J5",
        "dir": "in",
        "label": {
          "en": "IN 5"
        }
      },
      {
        "ref": "J6",
        "dir": "out",
        "label": {
          "en": "OUT"
        }
      }
    ]
  },
  "SEL-V": {
    "schemaVersion": 1,
    "id": "tzdm-sel-v",
    "name": {
      "en": "Voltage Selector",
      "ja": "ボルテージセレクター"
    },
    "description": {
      "en": "Select one of three voltage presets and add an offset. Each individual channel also has its own output.",
      "ja": "3つの基準電圧をスライダーで作り、切り替えて出力。オフセット入力付き。"
    },
    "panels": [
      {
        "id": "tzdm-sel-v-3u",
        "family": "TZDM",
        "u": 3,
        "hp": 8,
        "ports": [
          "J1",
          "J2",
          "J3",
          "J8",
          "J4",
          "J5",
          "J6",
          "J7"
        ],
        "controls": [
          "RV1",
          "RV2",
          "RV3",
          "RV4",
          "RV5",
          "RV6",
          "RV7",
          "SW1"
        ],
        "layout": {
          "id": "tzdm-sel-v-3u",
          "module": "tzdm-sel-v",
          "units": 3,
          "hp": 8,
          "w": 40.3,
          "h": 128.5,
          "screws": [
            [
              34.255,
              3
            ],
            [
              6.045,
              125.5
            ]
          ],
          "parts": [
            {
              "ref": "J1",
              "kind": "in",
              "name": "IN 1",
              "x": 7,
              "y": 76.15,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J2",
              "kind": "in",
              "name": "IN 2",
              "x": 20.15,
              "y": 76.15,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J3",
              "kind": "in",
              "name": "IN 3",
              "x": 33.3,
              "y": 76.15,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J4",
              "kind": "out",
              "name": "OUT 1",
              "x": 7,
              "y": 89.65,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J5",
              "kind": "out",
              "name": "OUT 2",
              "x": 20.15,
              "y": 89.65,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J6",
              "kind": "out",
              "name": "OUT 3",
              "x": 33.3,
              "y": 89.65,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J7",
              "kind": "out",
              "name": "MAIN",
              "x": 33.3,
              "y": 113.1,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J8",
              "kind": "in",
              "name": "OFFSET",
              "x": 7,
              "y": 113.1,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "RV1",
              "kind": "slider",
              "name": "V1",
              "x": 7,
              "y": 32.1,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": [
                3,
                38,
                1.5
              ]
            },
            {
              "ref": "RV2",
              "kind": "slider",
              "name": "V2",
              "x": 20.15,
              "y": 32.1,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": [
                3,
                38,
                1.5
              ]
            },
            {
              "ref": "RV3",
              "kind": "slider",
              "name": "V3",
              "x": 33.3,
              "y": 32.1,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": [
                3,
                38,
                1.5
              ]
            },
            {
              "ref": "RV4",
              "kind": "trimmer",
              "name": "ATTEN",
              "x": 7,
              "y": 60.8,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "RV5",
              "kind": "trimmer",
              "name": "ATTEN",
              "x": 20.15,
              "y": 60.8,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "RV6",
              "kind": "trimmer",
              "name": "ATTEN",
              "x": 33.3,
              "y": 60.8,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "RV7",
              "kind": "trimmer",
              "name": "ATTEN",
              "x": 20.15,
              "y": 110.95,
              "bore": 7,
              "centred": true,
              "red": false,
              "window": []
            },
            {
              "ref": "SW1",
              "kind": "toggle",
              "name": "",
              "x": 33.3,
              "y": 100.75,
              "bore": 5.8,
              "centred": false,
              "red": false,
              "window": [],
              "sideways": true
            }
          ]
        },
        "points": [
          {
            "id": "tzdm-sel-v-3u/RV1",
            "ref": "RV1",
            "x": 17.37,
            "y": 24.981,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "V1"
            },
            "body": {
              "en": "Set the first base voltage. IN 1 is scaled before it is added.",
              "ja": "1番目の基準電圧です。深さを調整した IN 1 を加えます。"
            }
          },
          {
            "id": "tzdm-sel-v-3u/RV2",
            "ref": "RV2",
            "x": 50,
            "y": 24.981,
            "category": "control",
            "color": "#ff8b4d",
            "label": {
              "en": "V2"
            },
            "body": {
              "en": "Set a second voltage and compare it with V1 using the selector.",
              "ja": "2番目の電圧を設定し、セレクターで V1 と比較できます。"
            }
          },
          {
            "id": "tzdm-sel-v-3u/SW1",
            "ref": "SW1",
            "x": 82.63,
            "y": 78.405,
            "category": "mode",
            "color": "#b49bff",
            "label": {
              "en": "Select"
            },
            "body": {
              "en": "Each click cycles between three sources. Their dedicated outputs stay active.",
              "ja": "押すたびに3つの電圧を順に選びます。個別出力は常に有効です。"
            }
          },
          {
            "id": "tzdm-sel-v-3u/J7",
            "ref": "J7",
            "x": 82.63,
            "y": 88.016,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "MAIN"
            },
            "body": {
              "en": "MAIN combines the selected channel and the common offset input.",
              "ja": "選択されたチャンネルに共通の OFFSET 入力を加えて出力します。"
            }
          }
        ]
      }
    ],
    "markdown": {
      "en": "## Voltage Selector\nSelect one of three voltage presets and add an offset. Each individual channel also has its own output.\n\n### Patch tip\nUse the three stored levels to set filter positions.",
      "ja": "## ボルテージセレクター\n3つの基準電圧をスライダーで作り、切り替えて出力。オフセット入力付き。\n\n### パッチのヒント\n3つの電圧でフィルターの開き具合を切り替えます。"
    },
    "baseProperties": {
      "id": "instance ID within rack",
      "type": "module definition ID",
      "t": "model code",
      "panelId": "panel ID",
      "row": "row index",
      "hp": "left edge in HP",
      "alias": "display name",
      "color": "label color",
      "locked": "position lock",
      "muted": "mute",
      "p": "physical parameters by reference",
      "markdown": "localized notes",
      "properties": "user fields with own ID"
    },
    "extensions": [
      {
        "id": "audio.trim",
        "bind": "trim",
        "type": "number",
        "label": {
          "en": "Output trim",
          "ja": "出力補正"
        },
        "min": 0,
        "max": 1.5,
        "step": 0.01,
        "default": 1
      },
      {
        "id": "audio.invert",
        "bind": "invert",
        "type": "boolean",
        "label": {
          "en": "Invert polarity",
          "ja": "極性を反転"
        },
        "default": false
      }
    ],
    "routing": {
      "nodes": [
        {
          "id": "J1",
          "label": {
            "en": "IN 1"
          },
          "refs": [
            "J1"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J2",
          "label": {
            "en": "IN 2"
          },
          "refs": [
            "J2"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J3",
          "label": {
            "en": "IN 3"
          },
          "refs": [
            "J3"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "ch0",
          "label": {
            "en": "V1 + CV"
          },
          "refs": [
            "RV1",
            "RV4"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "ch1",
          "label": {
            "en": "V2 + CV"
          },
          "refs": [
            "RV2",
            "RV5"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "ch2",
          "label": {
            "en": "V3 + CV"
          },
          "refs": [
            "RV3",
            "RV6"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "J4",
          "label": {
            "en": "OUT 1"
          },
          "refs": [
            "J4"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J5",
          "label": {
            "en": "OUT 2"
          },
          "refs": [
            "J5"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J6",
          "label": {
            "en": "OUT 3"
          },
          "refs": [
            "J6"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "SW1",
          "label": {
            "en": "Select",
            "ja": "選択"
          },
          "refs": [
            "SW1"
          ],
          "role": "control",
          "color": "#ff8b4d"
        },
        {
          "id": "J8",
          "label": {
            "en": "OFFSET"
          },
          "refs": [
            "J8"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J7",
          "label": {
            "en": "MAIN"
          },
          "refs": [
            "J7"
          ],
          "role": "out",
          "color": "#54d9ba"
        }
      ],
      "edges": [
        [
          "J4",
          "SW1"
        ],
        [
          "J5",
          "SW1"
        ],
        [
          "J6",
          "SW1"
        ],
        [
          "J1",
          "ch0"
        ],
        [
          "J2",
          "ch1"
        ],
        [
          "J3",
          "ch2"
        ],
        [
          "ch0",
          "J4"
        ],
        [
          "ch1",
          "J5"
        ],
        [
          "ch2",
          "J6"
        ],
        [
          "SW1",
          "J7"
        ],
        [
          "J8",
          "J7"
        ]
      ],
      "description": {
        "en": "Use the three stored levels to set filter positions.",
        "ja": "3つの電圧でフィルターの開き具合を切り替えます。"
      }
    },
    "ports": [
      {
        "ref": "J1",
        "dir": "in",
        "label": {
          "en": "IN 1"
        }
      },
      {
        "ref": "J2",
        "dir": "in",
        "label": {
          "en": "IN 2"
        }
      },
      {
        "ref": "J3",
        "dir": "in",
        "label": {
          "en": "IN 3"
        }
      },
      {
        "ref": "J8",
        "dir": "in",
        "label": {
          "en": "OFFSET"
        }
      },
      {
        "ref": "J4",
        "dir": "out",
        "label": {
          "en": "OUT 1"
        }
      },
      {
        "ref": "J5",
        "dir": "out",
        "label": {
          "en": "OUT 2"
        }
      },
      {
        "ref": "J6",
        "dir": "out",
        "label": {
          "en": "OUT 3"
        }
      },
      {
        "ref": "J7",
        "dir": "out",
        "label": {
          "en": "MAIN"
        }
      }
    ]
  },
  "MINMAX": {
    "schemaVersion": 1,
    "id": "tzdm-minmax",
    "name": {
      "en": "Min / Max",
      "ja": "最小値・最大値"
    },
    "description": {
      "en": "Compare two voltages and route the larger and smaller values to separate jacks. Two banks work independently.",
      "ja": "2つの電圧を比べて高い方と低い方を個別に出力する回路が2組あります。"
    },
    "panels": [
      {
        "id": "tzdm-minmax-3u",
        "family": "TZDM",
        "u": 3,
        "hp": 2,
        "ports": [
          "J1",
          "J2",
          "J5",
          "J6",
          "J3",
          "J4",
          "J7",
          "J8"
        ],
        "controls": [],
        "layout": {
          "id": "tzdm-minmax-3u",
          "module": "tzdm-minmax",
          "units": 3,
          "hp": 2,
          "w": 9.8,
          "h": 128.5,
          "screws": [
            [
              6.295,
              3
            ],
            [
              3.505,
              125.5
            ]
          ],
          "parts": [
            {
              "ref": "J1",
              "kind": "in",
              "name": "A1",
              "x": 4.9,
              "y": 15.4,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J2",
              "kind": "in",
              "name": "A2",
              "x": 4.9,
              "y": 29.08,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J3",
              "kind": "out",
              "name": "MAX",
              "x": 4.9,
              "y": 42.76,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J4",
              "kind": "out",
              "name": "MIN",
              "x": 4.9,
              "y": 56.44,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J5",
              "kind": "in",
              "name": "B1",
              "x": 4.9,
              "y": 70.12,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J6",
              "kind": "in",
              "name": "B2",
              "x": 4.9,
              "y": 83.8,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J7",
              "kind": "out",
              "name": "MAX",
              "x": 4.9,
              "y": 97.48,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J8",
              "kind": "out",
              "name": "MIN",
              "x": 4.9,
              "y": 111.16,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            }
          ]
        },
        "points": [
          {
            "id": "tzdm-minmax-3u/J1",
            "ref": "J1",
            "x": 50,
            "y": 11.984,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "A1"
            },
            "body": {
              "en": "First voltage of the A bank. Try a moving envelope.",
              "ja": "A 系統で比較する1つ目の電圧です。変化するエンベロープなどを入れます。"
            }
          },
          {
            "id": "tzdm-minmax-3u/J2",
            "ref": "J2",
            "x": 50,
            "y": 22.63,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "A2"
            },
            "body": {
              "en": "Set a reference with AO or compare a second moving signal.",
              "ja": "AO で作った基準電圧か、もう一つの動く信号を入れます。"
            }
          },
          {
            "id": "tzdm-minmax-3u/J3",
            "ref": "J3",
            "x": 50,
            "y": 33.276,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "MAX"
            },
            "body": {
              "en": "MAX follows whichever input is higher at each instant.",
              "ja": "その瞬間に A1 と A2 のうち高い方の電圧を出します。"
            }
          },
          {
            "id": "tzdm-minmax-3u/J4",
            "ref": "J4",
            "x": 50,
            "y": 43.922,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "MIN"
            },
            "body": {
              "en": "MIN follows the lower input. Use a fixed voltage to cap an envelope.",
              "ja": "低い方の電圧を出します。片方を固定するとエンベロープの上限を決められます。"
            }
          }
        ]
      }
    ],
    "markdown": {
      "en": "## Min / Max\nCompare two voltages and route the larger and smaller values to separate jacks. Two banks work independently.\n\n### Patch tip\nA fixed voltage can act as a ceiling for a changing signal.",
      "ja": "## 最小値・最大値\n2つの電圧を比べて高い方と低い方を個別に出力する回路が2組あります。\n\n### パッチのヒント\n固定電圧で変化する信号に上限を設けられます。"
    },
    "baseProperties": {
      "id": "instance ID within rack",
      "type": "module definition ID",
      "t": "model code",
      "panelId": "panel ID",
      "row": "row index",
      "hp": "left edge in HP",
      "alias": "display name",
      "color": "label color",
      "locked": "position lock",
      "muted": "mute",
      "p": "physical parameters by reference",
      "markdown": "localized notes",
      "properties": "user fields with own ID"
    },
    "extensions": [
      {
        "id": "audio.trim",
        "bind": "trim",
        "type": "number",
        "label": {
          "en": "Output trim",
          "ja": "出力補正"
        },
        "min": 0,
        "max": 1.5,
        "step": 0.01,
        "default": 1
      },
      {
        "id": "audio.invert",
        "bind": "invert",
        "type": "boolean",
        "label": {
          "en": "Invert polarity",
          "ja": "極性を反転"
        },
        "default": false
      }
    ],
    "routing": {
      "nodes": [
        {
          "id": "J1",
          "label": {
            "en": "A1"
          },
          "refs": [
            "J1"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J2",
          "label": {
            "en": "A2"
          },
          "refs": [
            "J2"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J5",
          "label": {
            "en": "B1"
          },
          "refs": [
            "J5"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J6",
          "label": {
            "en": "B2"
          },
          "refs": [
            "J6"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "a",
          "label": {
            "en": "Compare A",
            "ja": "A を比較"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "b",
          "label": {
            "en": "Compare B",
            "ja": "B を比較"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "J3",
          "label": {
            "en": "MAX A"
          },
          "refs": [
            "J3"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J4",
          "label": {
            "en": "MIN A"
          },
          "refs": [
            "J4"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J7",
          "label": {
            "en": "MAX B"
          },
          "refs": [
            "J7"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J8",
          "label": {
            "en": "MIN B"
          },
          "refs": [
            "J8"
          ],
          "role": "out",
          "color": "#54d9ba"
        }
      ],
      "edges": [
        [
          "J1",
          "a"
        ],
        [
          "J2",
          "a"
        ],
        [
          "J5",
          "b"
        ],
        [
          "J6",
          "b"
        ],
        [
          "a",
          "J3"
        ],
        [
          "a",
          "J4"
        ],
        [
          "b",
          "J7"
        ],
        [
          "b",
          "J8"
        ]
      ],
      "description": {
        "en": "A fixed voltage can act as a ceiling for a changing signal.",
        "ja": "固定電圧で変化する信号に上限を設けられます。"
      }
    },
    "ports": [
      {
        "ref": "J1",
        "dir": "in",
        "label": {
          "en": "A1"
        }
      },
      {
        "ref": "J2",
        "dir": "in",
        "label": {
          "en": "A2"
        }
      },
      {
        "ref": "J5",
        "dir": "in",
        "label": {
          "en": "B1"
        }
      },
      {
        "ref": "J6",
        "dir": "in",
        "label": {
          "en": "B2"
        }
      },
      {
        "ref": "J3",
        "dir": "out",
        "label": {
          "en": "MAX"
        }
      },
      {
        "ref": "J4",
        "dir": "out",
        "label": {
          "en": "MIN"
        }
      },
      {
        "ref": "J7",
        "dir": "out",
        "label": {
          "en": "MAX"
        }
      },
      {
        "ref": "J8",
        "dir": "out",
        "label": {
          "en": "MIN"
        }
      }
    ]
  },
  "SCOPES": {
    "schemaVersion": 1,
    "id": "tzdm-scopes",
    "name": {
      "en": "Oscilloscopes",
      "ja": "オシロスコープ"
    },
    "description": {
      "en": "Four monitoring paths pass the signal through. The Web model implements the pass-through jacks only.",
      "ja": "4つの信号を通しながら波形を確認。チャンネルごとに電圧と時間の表示範囲を調整します。"
    },
    "panels": [
      {
        "id": "tzdm-scopes-3u",
        "family": "TZDM",
        "u": 3,
        "hp": 12,
        "ports": [
          "J1",
          "J3",
          "J5",
          "J7",
          "J2",
          "J4",
          "J6",
          "J8"
        ],
        "controls": [],
        "layout": {
          "id": "tzdm-scopes-3u",
          "module": "tzdm-scopes",
          "units": 3,
          "hp": 12,
          "w": 60.6,
          "h": 128.5,
          "screws": [
            [
              54.555,
              3
            ],
            [
              6.045,
              125.5
            ]
          ],
          "parts": [
            {
              "ref": "J1",
              "kind": "in",
              "name": "IN",
              "x": 5,
              "y": 17.07,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J2",
              "kind": "out",
              "name": "OUT",
              "x": 5,
              "y": 30.75,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J3",
              "kind": "in",
              "name": "IN",
              "x": 5,
              "y": 44.43,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J4",
              "kind": "out",
              "name": "OUT",
              "x": 5,
              "y": 58.11,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J5",
              "kind": "in",
              "name": "IN",
              "x": 5,
              "y": 71.79,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J6",
              "kind": "out",
              "name": "OUT",
              "x": 5,
              "y": 85.47,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J7",
              "kind": "in",
              "name": "IN",
              "x": 5,
              "y": 99.15,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "J8",
              "kind": "out",
              "name": "OUT",
              "x": 5,
              "y": 112.83,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "RV1",
              "kind": "trimmer",
              "name": "VOLTS",
              "x": 53.4,
              "y": 15.64,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "RV2",
              "kind": "trimmer",
              "name": "TIME",
              "x": 53.4,
              "y": 29.26,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "RV3",
              "kind": "trimmer",
              "name": "VOLTS",
              "x": 53.4,
              "y": 42.88,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "RV4",
              "kind": "trimmer",
              "name": "TIME",
              "x": 53.4,
              "y": 56.5,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "RV5",
              "kind": "trimmer",
              "name": "VOLTS",
              "x": 53.4,
              "y": 70.12,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "RV6",
              "kind": "trimmer",
              "name": "TIME",
              "x": 53.4,
              "y": 83.74,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "RV7",
              "kind": "trimmer",
              "name": "VOLTS",
              "x": 53.4,
              "y": 97.36,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "RV8",
              "kind": "trimmer",
              "name": "TIME",
              "x": 53.4,
              "y": 110.98,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": []
            },
            {
              "ref": "W1",
              "kind": "screen",
              "name": "",
              "x": 27.365,
              "y": 23.91,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": [
                33.4,
                18.2,
                2
              ]
            },
            {
              "ref": "W2",
              "kind": "screen",
              "name": "",
              "x": 27.365,
              "y": 51.27,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": [
                33.4,
                18.2,
                2
              ]
            },
            {
              "ref": "W3",
              "kind": "screen",
              "name": "",
              "x": 27.365,
              "y": 78.63,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": [
                33.4,
                18.2,
                2
              ]
            },
            {
              "ref": "W4",
              "kind": "screen",
              "name": "",
              "x": 27.365,
              "y": 105.99,
              "bore": 7,
              "centred": false,
              "red": false,
              "window": [
                33.4,
                18.2,
                2
              ]
            }
          ]
        },
        "points": [
          {
            "id": "tzdm-scopes-3u/J1",
            "ref": "J1",
            "x": 8.251,
            "y": 13.284,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "IN"
            },
            "body": {
              "en": "First monitoring input. Insert this pair between a source and its destination.",
              "ja": "信号源と送り先の間に入れる、最初の観測用入力です。"
            }
          },
          {
            "id": "tzdm-scopes-3u/J2",
            "ref": "J2",
            "x": 8.251,
            "y": 23.93,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "OUT"
            },
            "body": {
              "en": "Passes J1 on to its destination. The Web model only simulates the through path.",
              "ja": "J1 の信号を次のモジュールへ送ります。Web 版はスルー経路のみを再現しています。"
            }
          },
          {
            "id": "tzdm-scopes-3u/J3",
            "ref": "J3",
            "x": 8.251,
            "y": 34.576,
            "category": "input",
            "color": "#73baff",
            "label": {
              "en": "IN"
            },
            "body": {
              "en": "Use the second pair for the signal after processing.",
              "ja": "処理後の信号を2番目の系統へ入れると、入力と出力を分けて配線できます。"
            }
          },
          {
            "id": "tzdm-scopes-3u/J4",
            "ref": "J4",
            "x": 8.251,
            "y": 45.222,
            "category": "output",
            "color": "#54d9ba",
            "label": {
              "en": "OUT"
            },
            "body": {
              "en": "This through output is independent of channel 1.",
              "ja": "チャンネル1から独立した、2番目のスルー出力です。"
            }
          }
        ]
      }
    ],
    "markdown": {
      "en": "## Oscilloscopes\nFour monitoring paths pass the signal through. The Web model implements the pass-through jacks only.\n\n### Patch tip\nThe through output carries the same signal to the next module.",
      "ja": "## オシロスコープ\n4つの信号を通しながら波形を確認。チャンネルごとに電圧と時間の表示範囲を調整します。\n\n### パッチのヒント\nスルー出力は同じ信号を次のモジュールへ送ります。"
    },
    "baseProperties": {
      "id": "instance ID within rack",
      "type": "module definition ID",
      "t": "model code",
      "panelId": "panel ID",
      "row": "row index",
      "hp": "left edge in HP",
      "alias": "display name",
      "color": "label color",
      "locked": "position lock",
      "muted": "mute",
      "p": "physical parameters by reference",
      "markdown": "localized notes",
      "properties": "user fields with own ID"
    },
    "extensions": [
      {
        "id": "audio.trim",
        "bind": "trim",
        "type": "number",
        "label": {
          "en": "Output trim",
          "ja": "出力補正"
        },
        "min": 0,
        "max": 1.5,
        "step": 0.01,
        "default": 1
      },
      {
        "id": "audio.invert",
        "bind": "invert",
        "type": "boolean",
        "label": {
          "en": "Invert polarity",
          "ja": "極性を反転"
        },
        "default": false
      }
    ],
    "routing": {
      "nodes": [
        {
          "id": "J1",
          "label": {
            "en": "IN 1"
          },
          "refs": [
            "J1"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J3",
          "label": {
            "en": "IN 2"
          },
          "refs": [
            "J3"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J5",
          "label": {
            "en": "IN 3"
          },
          "refs": [
            "J5"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "J7",
          "label": {
            "en": "IN 4"
          },
          "refs": [
            "J7"
          ],
          "role": "in",
          "color": "#73baff"
        },
        {
          "id": "tap0",
          "label": {
            "en": "Tap 1",
            "ja": "分岐 1"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "tap1",
          "label": {
            "en": "Tap 2",
            "ja": "分岐 2"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "tap2",
          "label": {
            "en": "Tap 3",
            "ja": "分岐 3"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "tap3",
          "label": {
            "en": "Tap 4",
            "ja": "分岐 4"
          },
          "refs": [],
          "role": "process",
          "color": "#b49bff"
        },
        {
          "id": "J2",
          "label": {
            "en": "OUT 1"
          },
          "refs": [
            "J2"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J4",
          "label": {
            "en": "OUT 2"
          },
          "refs": [
            "J4"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J6",
          "label": {
            "en": "OUT 3"
          },
          "refs": [
            "J6"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "J8",
          "label": {
            "en": "OUT 4"
          },
          "refs": [
            "J8"
          ],
          "role": "out",
          "color": "#54d9ba"
        },
        {
          "id": "screens",
          "label": {
            "en": "4 scope displays · hardware",
            "ja": "4画面の波形表示 · 実機"
          },
          "refs": [],
          "role": "monitor",
          "color": "#f8c659"
        }
      ],
      "edges": [
        [
          "J1",
          "tap0"
        ],
        [
          "J3",
          "tap1"
        ],
        [
          "J5",
          "tap2"
        ],
        [
          "J7",
          "tap3"
        ],
        [
          "tap0",
          "J2"
        ],
        [
          "tap1",
          "J4"
        ],
        [
          "tap2",
          "J6"
        ],
        [
          "tap3",
          "J8"
        ],
        [
          "J2",
          "screens"
        ],
        [
          "J4",
          "screens"
        ],
        [
          "J6",
          "screens"
        ],
        [
          "J8",
          "screens"
        ]
      ],
      "description": {
        "en": "The through output carries the same signal to the next module.",
        "ja": "スルー出力は同じ信号を次のモジュールへ送ります。"
      }
    },
    "ports": [
      {
        "ref": "J1",
        "dir": "in",
        "label": {
          "en": "IN"
        }
      },
      {
        "ref": "J3",
        "dir": "in",
        "label": {
          "en": "IN"
        }
      },
      {
        "ref": "J5",
        "dir": "in",
        "label": {
          "en": "IN"
        }
      },
      {
        "ref": "J7",
        "dir": "in",
        "label": {
          "en": "IN"
        }
      },
      {
        "ref": "J2",
        "dir": "out",
        "label": {
          "en": "OUT"
        }
      },
      {
        "ref": "J4",
        "dir": "out",
        "label": {
          "en": "OUT"
        }
      },
      {
        "ref": "J6",
        "dir": "out",
        "label": {
          "en": "OUT"
        }
      },
      {
        "ref": "J8",
        "dir": "out",
        "label": {
          "en": "OUT"
        }
      }
    ]
  }
}
