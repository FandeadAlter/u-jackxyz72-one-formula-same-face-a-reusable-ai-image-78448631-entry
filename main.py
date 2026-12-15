ENTRY = 'RATNA LOCK (*=never edit)\nFACE*: Ratna,34,Indonesian,long-oval,high cheeks,almond eyes,spacing=1 eye-width,straight nose,full lower lip,warm-brown porous skin,black bob. A="4mm-mole-L-eye|nick-R-brow|2mm-gap|L-part"\nSTYLE+LIGHT*: 35mm Portra400,fine grain,soft contrast,85mm f/2.8; 3200K tungsten key 45° cam-L,shadows+cream rim cam-R; teal fill; palette=amber/teal/cream; no neon/magenta/smoothing.\nTEMPLATE: "[FACE]+A+[STYLE+LIGHT] {scene=dawn warung}{pose=¾,to lens}{wardrobe=kebaya}{camera=chest-up}" Slots only; swap FACE+A=new face.\nSCENES (A verbatim,key fixed): 1 dawn warung,rain,steam: 4mm-mole-L-eye|nick-R-brow|2mm-gap|L-part 2 noon packed KRL,strap grip: 4mm-mole-L-eye|nick-R-brow|2mm-gap|L-part 3 night harbour,nets,sodium: 4mm-mole-L-eye|nick-R-brow|2mm-gap|L-part\nCHECK fail=redo: mole L unmirrored 3–5mm; nick R,L-part only;2mm upper gap if open; eyes 1-eye apart ±10%; nose-shadow cam-R; skin amber≠magenta/grey; palette⊆amber/teal/cream; pores+grain seen; fingers=5 unfused.'


def main() -> None:
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
