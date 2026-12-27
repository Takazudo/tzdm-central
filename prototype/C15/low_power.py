"""Local candidate for slow control loops and high-impedance voltage buffers."""
def selection():
    item=dict(manufacturer='Texas Instruments',mpn='OPA4990IPWR',suffix='OPA4990IPWR',
        supplier='TI store',order_code='OPA4990IPWR',package='TSSOP-14 (PW)',
        value_spec='Quad 1.1 MHz amplifier',tolerance='Input offset ±1.75 mV over temperature at VCM = V−',
        rating='2.7…40 V supply, −40…125 °C',assembly='unresolved',
        rationale='Reserve 160 µA per section for slow local functions with millivolt error allowance',
        gaps=[dict(field='assembly',consequence='No qualified reel or process for this role',
                   resolve='Check JLCPCB order mapping, then Global Sourcing and consignment for the exact TI reel'),
              dict(field='dynamic load',consequence='Bias and settling into switched capacitors affect stored targets',
                   resolve='Measure drift, reversal and step response at both operating temperatures and minimum supply')])
    def claim(keys):
        return ' · '.join(k+'='+item[k] for k in keys.split())
    return item,[
        dict(id='slow-spec',authority='manufacturer',date='2026-12-27',
             url='https://www.ti.com/lit/ds/symlink/opa4990.pdf',revision='SBOS933I',
             locator='Fig 5-8, §§6.3 and 6.7, orderable addendum',
             conditions=claim('manufacturer mpn suffix package value_spec tolerance rating')+' · All four sections unloaded, 160 µA maximum per section over temperature',
             verdict='PASS - primary-source confirmed'),
        dict(id='slow-order',authority='supplier',date='2026-12-27',
             url='https://www.ti.com/product/OPA4990/part-details/OPA4990IPWR',
             revision='TI order page 2026-12-27',locator='Part details, PW and 14 pins',
             conditions=claim('manufacturer mpn package supplier order_code'),
             verdict='CONFIRMED - distributor identity only')]
