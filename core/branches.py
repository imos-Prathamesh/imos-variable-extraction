# Source : core/branches.py
# Analogy: Menu of database tables — lists every table to check, which columns to read, and where to go next.
"""
Typed branch definitions.
Each Branch describes exactly one table in the flow:
  match_table    – the table to query
  match_column   – the column that must equal the incoming value
  filter_column  – the INORDER / ORDERID column filtered to blank/NULL
  value_columns  – the columns whose values are extracted and classified
  next_state     – where the extracted values go after classification
  label          – human-readable name for logging
"""
from __future__ import annotations

from dataclasses import dataclass, field, replace


STATE_CONISITU        = "CONISITU"
STATE_CONNECTIONS     = "CONNECTIONS"
STATE_CONNSELTREE     = "CONNSELTREE"
STATE_CONNDESC        = "CONNDESC"
STATE_CONNEXTRA       = "CONNEXTRA"
STATE_CONNSELATTR     = "CONNSELATTR"
STATE_CONNGROUPS      = "CONNGROUPS"
STATE_WORKGROUP_PRF   = "WORKGROUP_PRF"
STATE_WORKGROUP_CONT  = "WORKGROUP_CONTOUR"
STATE_PROFIL          = "PROFIL"
STATE_PROFIL_GEOM     = "PROFIL_GEOM"
STATE_RENDER          = "RENDER"
STATE_CONTELEM        = "CONTELEM"
STATE_NUT_ERB         = "NUT_ERB"
STATE_EXTRUPAR        = "EXTRUPAR"
STATE_EXTRUCON        = "EXTRUCON"
STATE_IDENT           = "IDENT"
STATE_DESCRIPTOR      = "DESCRIPTOR"
STATE_IMOS            = "IMOS"
STATE_MAT             = "MAT"
STATE_SURF            = "SURF"
STATE_CONNECTIONSATTR = "CONNECTIONSATTR"
STATE_TERMINAL        = "TERMINAL"
STATE_ARTCALC         = "ARTCALC"
STATE_DESIGN          = "DESIGN"
STATE_LNGSOCKL        = "LNGSOCKL"
STATE_KMS             = "KMS"
STATE_KMSPROF         = "KMSPROF"
STATE_KMSBEARB        = "KMSBEARB"
STATE_KMSCONNECTIONS  = "KMSCONNECTIONS"
STATE_MPPCPNTS        = "MPPCPNTS"
STATE_MPPSUBPA        = "MPPSUBPA"
STATE_MPPEXTRU        = "MPPEXTRU"
STATE_LNGARBPL        = "LNGARBPL"
STATE_LNGLICHL        = "LNGLICHL"
STATE_LNGKRANL        = "LNGKRANL"
STATE_MPPSPNTS        = "MPPSPNTS"
STATE_BLENDE          = "BLENDE"
STATE_ANGLELFR_CP     = "ANGLELFR_CP"
STATE_CSIDE           = "CSIDE"
STATE_CABBACK         = "CABBACK"
STATE_DOOR            = "DOOR"
STATE_DOORSING        = "DOORSING"
STATE_GRIFF           = "GRIFF"
STATE_PULLHEIGHT      = "PULLHEIGHT"
STATE_DOOR_FLAP       = "DOOR_FLAP"
STATE_DOOR_DOUBLE     = "DOOR_DOUBLE"
STATE_IMOSDOORSINFO   = "IMOSDOORSINFO"
STATE_IMOSDOORSINGLE  = "IMOSDOORSINGLE"
STATE_IMOSDOORSINFO_BIFOLD  = "IMOSDOORSINFO_BIFOLD"
STATE_IMOSDOORSINGLE_BIFOLD = "IMOSDOORSINGLE_BIFOLD"
STATE_IMOSDOORSINFO_FOLDSLIDE  = "IMOSDOORSINFO_FOLDSLIDE"
STATE_IMOSDOORSINGLE_FOLDSLIDE = "IMOSDOORSINGLE_FOLDSLIDE"
STATE_IMOSDOORSINFO_TAMBOUR_V  = "IMOSDOORSINFO_TAMBOUR_V"
STATE_IMOSDOORSINFO_TAMBOUR_H  = "IMOSDOORSINFO_TAMBOUR_H"
STATE_ANGLZONE       = "ANGLZONE"
STATE_CABIN          = "CABIN"
STATE_ANGLZONE_RAIL  = "ANGLZONE_RAIL"
STATE_CABIN_RAIL     = "CABIN_RAIL"
STATE_TRAVERSE_RAIL  = "TRAVERSE_RAIL"
STATE_ANGLZONE_PANEL_SHELF = "ANGLZONE_PANEL_SHELF"
STATE_ANGLZONE_RAIL_SHELF  = "ANGLZONE_RAIL_SHELF"


@dataclass
class Branch:
    label: str
    match_table: str
    match_column: str
    filter_column: str        # INORDER or ORDERID; blank/NULL filter applied
    value_columns: list[str]
    next_state: str           # state after classification
    order_columns: list[str] = field(default_factory=list)  # ORDER BY hint


# ─────────────────────────────────────────────────────────────────────────────
# Branch registry
# ─────────────────────────────────────────────────────────────────────────────

BRANCHES: dict[str, Branch] = {

    STATE_CONNECTIONS: Branch(
        label="CONNECTIONS",
        match_table="CONNECTIONS",
        match_column="NAME",
        filter_column="INORDER",
        value_columns=[
            "CONNDIRECT", "LINDIV", "LINDIV2", "ROTATION",
            "GROOVE", "POSPART0VAR", "POSPART1VAR", "SNAPRADI", "VARIANT",
        ],
        next_state=STATE_CONNECTIONS,
        order_columns=["CONNUM"],
    ),

    STATE_CONNSELTREE: Branch(
        label="CONNSELTREE",
        match_table="CONNSELTREE",
        match_column="NAME",
        filter_column="INORDER",
        value_columns=["CHILDID"],
        next_state=STATE_CONNECTIONS,
        order_columns=["COMPONENT", "PARENTNUM", "CHILDNUM", "POSNUM"],
    ),

    STATE_CONNDESC: Branch(
        label="CONNDESC",
        match_table="CONNDESC",
        match_column="NAME",
        filter_column="INORDER",
        value_columns=["ARTICLE_ID", "ORDER_ID", "SPRICE", "SCFACTOR", "SWEIGHT"],
        next_state=STATE_TERMINAL,
        order_columns=["ORDER_ID"],
    ),

    STATE_CONNEXTRA: Branch(
        label="CONNEXTRA",
        match_table="CONNEXTRA",
        match_column="NAME",
        filter_column="INORDER",
        value_columns=["CONNVALUE"],
        next_state=STATE_TERMINAL,
        order_columns=["ATTRIBUTE"],
    ),

    STATE_CONNSELATTR: Branch(
        label="CONNSELATTR",
        match_table="CONNSELATTR",
        match_column="NAME",
        filter_column="INORDER",
        value_columns=["CONNVALUE"],
        next_state=STATE_TERMINAL,
        order_columns=[],
    ),

    STATE_CONNGROUPS: Branch(
        label="CONNGROUPS",
        match_table="CONNGROUPS",
        match_column="NAME",
        filter_column="INORDER",
        value_columns=["CONNGROUP"],
        next_state=STATE_WORKGROUP_PRF,
        order_columns=["LFDNR"],
    ),

    STATE_WORKGROUP_PRF: Branch(
        label="WORKGROUP(PRF)",
        match_table="WORKGROUP",
        match_column="NAME",
        filter_column="INORDER",
        value_columns=["PRF"],
        next_state=STATE_PROFIL,
        order_columns=["MACHINING_SEQ"],
    ),

    STATE_WORKGROUP_CONT: Branch(
        label="WORKGROUP(CONTOUR)",
        match_table="WORKGROUP",
        match_column="NAME",
        filter_column="INORDER",
        value_columns=["CONTOUR"],
        next_state=STATE_CONTELEM,
        order_columns=["MACHINING_SEQ"],
    ),

    STATE_PROFIL: Branch(
        label="PROFIL",
        match_table="PROFIL",
        match_column="NAME",
        filter_column="INORDER",
        value_columns=[
            "SPRFTHK", "SPRFDE", "SCOST", "SCFACTOR",
            "SCPLUSV", "SCPLUSSTAER", "PRFDESCR", "RENDER_PRZ", "VPART_MAT",
        ],
        next_state=STATE_CONTELEM,
        order_columns=["THK"],
    ),

    STATE_PROFIL_GEOM: Branch(
        label="PROFIL→PRFDESCR→contelem",
        match_table="contelem",
        match_column="CNAME",
        filter_column="INORDER",
        value_columns=[
            "STARTANGLE", "ENDANGLE", "SSTARTANGL", "SENDANGLE",
            "SENDPOINTX", "SENDPOINTY", "SPOINT2X", "SPOINT2Y",
            "SLENDIA", "SLENRAD", "SFILLETRAD", "SWIDTH",
        ],
        next_state=STATE_TERMINAL,
        order_columns=["ID"],
    ),

    STATE_RENDER: Branch(
        label="RENDER",
        match_table="RENDER",
        match_column="NAME",
        filter_column="INORDER",
        value_columns=["CODE1", "CODE2", "CODE3", "SCOST", "SCFACTOR"],
        next_state=STATE_TERMINAL,
        order_columns=[],
    ),

    STATE_CONTELEM: Branch(
        label="contelem",
        match_table="contelem",
        match_column="CNAME",
        filter_column="INORDER",
        value_columns=[
            "STARTANGLE", "ENDANGLE", "SSTARTANGL", "SENDANGLE",
            "SENDPOINTX", "SENDPOINTY", "SPOINT2X", "SPOINT2Y",
            "SLENDIA", "SLENRAD", "SFILLETRAD", "SWIDTH", "PROFILE",
        ],
        next_state=STATE_TERMINAL,
        order_columns=["ID"],
    ),

    STATE_NUT_ERB: Branch(
        label="nut_erb",
        match_table="nut_erb",
        match_column="NAME",
        filter_column="INORDER",
        value_columns=[
            "LIN_TEIL",
            "SFUGE_X", "SFUGE_Y", "SLANGUEBV", "SLANGUEBH",
            "SWGTYPE", "SMACHCLASS",
            "SGAP_X_LEFT", "SGAP_X_RIGHT",
            "MERGE_GROOVES_RADIUS",
            "PRFNAMEBO", "PRFNAMESE",
        ],
        next_state=STATE_TERMINAL,
        order_columns=[],
    ),

    STATE_MAT: Branch(
        label="MAT",
        match_table="MAT",
        match_column="NAME",
        filter_column="INORDER",
        value_columns=[
            "RENDER_PRZ", "STHK", "STHK_ORD", "SCFACTOR",
            "SCOST", "SDWEIGHT", "OVERSIZEX", "OVERSIZEY",
        ],
        next_state=STATE_CONNECTIONS,
        order_columns=[],
    ),

    STATE_SURF: Branch(
        label="SURF",
        match_table="SURF",
        match_column="NAME",
        filter_column="INORDER",
        value_columns=[
            "RENDER_PRZ", "OVERSIZEX", "OVERSIZEY", "SCFACTOR",
            "SCOST", "STHK", "STHK_ORD", "VPART_MAT",
        ],
        next_state=STATE_CONNECTIONS,
        order_columns=[],
    ),

    STATE_EXTRUPAR: Branch(
        label="extrupar",
        match_table="extrupar",
        match_column="NAME",
        filter_column="INORDER",
        value_columns=[
            "SECTNAME", "CONT", "GROOVE", "GAP",
            "ORDERID", "ARTIKELNR", "RENDER", "INFOFOLDER",
            "SCFACTOR", "SLWEIGHT", "SAUFMASS",
            "SCOST", "SSIZEX", "SSIZEY", "SREFX", "SREFY", "SWALLSTREN",
            "TEXT", "TEXT2", "MAT", "SURF", "MATOR", "SURFOR",
        ],
        next_state=STATE_EXTRUCON,
        order_columns=["CHILDNUM"],
    ),

    STATE_EXTRUCON: Branch(
        label="extrucon",
        match_table="extrucon",
        match_column="NAME",
        filter_column="INORDER",
        value_columns=[
            "CONNAME", "LINTEIL",
            "SDISTANCE", "SDISTANCEZ", "SROT", "SSNAPRAD",
        ],
        next_state=STATE_CONNECTIONS,   # CONNAME returns to CONNECTIONS
        order_columns=["CHILDNUM"],
    ),

    STATE_CONNECTIONSATTR: Branch(
        label="CONNECTIONSATTR",
        match_table="CONNECTIONSATTR",
        match_column="SITUNAME",
        filter_column="INORDER",
        value_columns=["CONNVALUE"],
        next_state=STATE_TERMINAL,
        order_columns=[],
    ),

    STATE_IDENT: Branch(
        label="ident",
        match_table="ident",
        match_column="NAME",
        filter_column="INORDER",
        value_columns=[
            "COMMENT", "NCNUMBER", "INFO1", "INFO2", "INFO3", "INFO4", "INFO5",
            "INFO6", "INFO7", "INFO8", "INFO9", "INFO10",
            "SERIALTEXT", "ARTICLE_ID",
        ],
        next_state=STATE_TERMINAL,
        order_columns=[],
    ),

    STATE_ARTCALC: Branch(
        label="ARTCALC",
        match_table="ARTCALC",
        match_column="NAME",
        filter_column="INORDER",
        value_columns=["FORMULA"],
        next_state=STATE_TERMINAL,
        order_columns=[],
    ),

    STATE_DESIGN: Branch(
        label="design",
        match_table="design",
        match_column="NAME",
        filter_column="INORDER",
        value_columns=[
            "GROOVE",
            "SSENSRAD", "SMAXLENGAP", "SINSETGAPT", "SINSETGAPB", "SINSETGAPR",
            "SINSETGAPL", "SINSETGAPI", "SFTOP", "SFBOTTOM", "SFRIGHT", "SFLEFT",
            "SONSETGAPI", "SONSETLAYT", "SONSETLAYB", "SONSETLAYR", "SONSETLAYL",
            "SONSETLAYI", "SFCTRHOR", "SFCTRVERT", "SMIDDLGAPI", "SRASTER",
            "SFRONTDIST", "SBACKDIST", "SSOCKETHGT",
            "SOCKET", "ONEQUALINS", "ONEQUALLAY",
        ],
        next_state=STATE_TERMINAL,
        order_columns=[],
    ),

    STATE_LNGSOCKL: Branch(
        label="lngsockl",
        match_table="lngsockl",
        match_column="NAME",
        filter_column="INORDER",
        value_columns=[
            "ARTCALC1", "ARTCALC2", "ARTCALC3", "CPINFO",
            "KMS_PLATTE", "KMS_LEI_VO", "KMS_LEI_HI", "KMS_LEI_RE", "KMS_LEI_LI", "KMS_STZ",
            "LZ_STZ", "PK_PRINZIP",
            "SEINR_VO", "SEINR_HI", "SEINR_LI", "SEINR_RE", "SZ_OFFSET",
            "SDIA_UBS_H", "SDIA_UBS_V", "SDIA_UB_HY", "SDIA_UB_VY", "SEINR_ECK",
            "SOFFSET_H", "SLEIS_HOEH", "SMIN_LAENG", "SMAX_LAENG", "SOFFST_STZ",
            "OFFSET_HOR", "LEIS_HOEHE", "MIN_LAENGE", "MAX_LAENGE", "BAUART",
            "EINRUCK_VO", "EINRUCK_HI", "EINRUCK_LI", "EINRUCK_RE", "TRENWINKEL",
            "Z_OFFSET", "EINR_ECK",
        ],
        next_state=STATE_TERMINAL,
        order_columns=[],
    ),

    STATE_KMS: Branch(
        label="KMS",
        match_table="KMS",
        match_column="NAME",
        filter_column="INORDER",
        value_columns=[
            "BENDCONT", "PLANNAME", "INFONAME", "MATERIAL", "SURF0", "SURF1",
            "GRAIN", "GRAINOR", "SUR0_GRNOR", "SUR1_GRNOR",
            "COLORTOP", "COLORBOTTOM", "SVIRTTHK",
        ],
        next_state=STATE_TERMINAL,
        order_columns=[],
    ),

    STATE_KMSCONNECTIONS: Branch(
        label="KMSCONNECTIONS",
        match_table="KMSCONNECTIONS",
        match_column="KMSNAME",
        filter_column="INORDER",
        value_columns=["CONNECTID"],
        next_state=STATE_CONNECTIONS,
        order_columns=[],
    ),

    STATE_KMSPROF: Branch(
        label="kmsprof",
        match_table="kmsprof",
        match_column="KMSNAME",
        filter_column="INORDER",
        value_columns=["CONNECTID", "CONTOUR", "INFONAME", "KMSPRFCOLOR", "MVKPRINZIP", "PROFILE"],
        next_state=STATE_TERMINAL,
        order_columns=[],
    ),

    STATE_KMSBEARB: Branch(
        label="kmsbearb",
        match_table="kmsbearb",
        match_column="KMSNAME",
        filter_column="INORDER",
        value_columns=[
            "DIAMETER", "WIDTH", "DEEPNES", "OFFSET", "FACTOR", "GRANGLE",
            "SPLINX", "SPLINY", "SPLINZ", "EPLINX", "EPLINY", "EPLINZ",
            "DISTANCE", "ANGLE", "SDIAMETER", "SDEEPNES",
            "SCOUNTERSINK_H", "SCOUNTERSINK_B",
            "SPARAM_04", "SPARAM_05", "SPARAM_06", "SPARAM_07", "SPARAM_14", "SWIDTH",
            "TYPE", "NAME",
        ],
        next_state=STATE_TERMINAL,
        order_columns=[],
    ),

    STATE_MPPCPNTS: Branch(
        label="mppcpnts",
        match_table="mppcpnts",
        match_column="KMSNAME",
        filter_column="INORDER",
        value_columns=["LIN_X", "LIN_Y"],
        next_state=STATE_TERMINAL,
        order_columns=[],
    ),

    STATE_MPPEXTRU: Branch(
        label="mppextru",
        match_table="mppextru",
        match_column="KMSNAME",
        filter_column="INORDER",
        value_columns=[
            "PRINZIP", "ROT", "ZOFFSET", "EGEHRVAL", "SGEHRVAL", "SEGEHRVAL",
            "SSGEHRVAL", "SZOFFSET", "SROT", "Z_START", "PLUS_THK",
        ],
        next_state=STATE_TERMINAL,
        order_columns=[],
    ),

    STATE_MPPSUBPA: Branch(
        label="mppsubpa",
        match_table="mppsubpa",
        match_column="KMSNAME",
        filter_column="INORDER",
        value_columns=[
            "SUBKMS", "CPNUM", "SINGLE_LAYER_PART", "ZOFFSET", "XOR", "ZSIZE", "ROTEDGES",
            "SZOFFSET", "SZSIZE", "BTSTAERKE", "CUTOUT_WIDTH", "CONTOUR_OFFSET",
        ],
        next_state=STATE_TERMINAL,
        order_columns=[],
    ),

    STATE_MPPSPNTS: Branch(
        label="mppspnts",
        match_table="mppspnts",
        match_column="KMSNAME",
        filter_column="INORDER",
        value_columns=["DISTANCE", "OFFSET"],
        next_state=STATE_TERMINAL,
        order_columns=[],
    ),
}

# lngarbpl / lnglichl / lngkranl have exactly the same columns as lngsockl
for _state, _table in (
    (STATE_LNGARBPL, "lngarbpl"),
    (STATE_LNGLICHL, "lnglichl"),
    (STATE_LNGKRANL, "lngkranl"),
):
    BRANCHES[_state] = replace(BRANCHES[STATE_LNGSOCKL], label=_table, match_table=_table)

BRANCHES[STATE_BLENDE] = Branch(
    label="BLENDE",
    match_table="BLENDE",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=["SBREITE", "SUEBERST_O", "SUEBERST_U", "SEINRUECKG", "SUEBERST_F", "CPINFO", "KMS"],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

BRANCHES[STATE_CSIDE] = Branch(
    label="CSIDE",
    match_table="CSIDE",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=[
        "KMS", "MDRFLAG", "CPINFO", "REF_VER",
        "SRASTER", "SDIAMETER", "SDISTSTART", "SDISTSEND", "SWGTYPE", "SMACHCLASS", "SDEPTH",
        "SDISTFRONT", "SDISTBACK", "LT_VER",
    ],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

BRANCHES[STATE_CABBACK] = Branch(
    label="CABBACK",
    match_table="CABBACK",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=[
        "CONDIST", "NUTUSTLAEN", "NUTUSTL_KR", "NUTUSTL_UB", "NUTUSTL_OB",
        "NUTUSTQUER", "NUTUSTTIEF", "FLNUT_AUS", "FLNUT_A_KR", "FLNUT_A_UB",
        "FLNUT_A_OB", "FLVERB_KS", "FLVERB_BOD", "FLNUT_TDEF", "DISTUP",
        "DISTLR", "THKINCLDED", "CONDSTART", "CONDEND", "RGRDEL", "RGRDER",
        "RGRDET", "RGRDEB", "SRGRDEL", "SRGRDER", "SRGRDET", "SRGRDEB",
        "SDISTLR", "SCONDIST", "SCONDSTART", "SCONDEND",
        "CPINFO", "KMS", "NUT_ERB",
    ],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

BRANCHES[STATE_DOOR] = Branch(
    label="DOOR",
    match_table="DOOR",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=[
        "NOD", "DJOIN", "FR_ABW_AKT", "SFRONTDIS", "SFRONTDISR",
        "CPINFO", "NUT_ERB", "TUER_L",
        "DISTC", "DISTJ", "DISTUP", "DISTDN", "SDISTC", "SDISTJ", "SDISTUP", "SDISTDN",
    ],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

BRANCHES[STATE_DOORSING] = Branch(
    label="DOORSING",
    match_table="DOORSING",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=["ALTLIN_BUFFER", "GRIFF_MITT", "GRIFF_L", "GRIFF_R", "KMS"],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

BRANCHES[STATE_GRIFF] = Branch(
    label="GRIFF",
    match_table="GRIFF",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=["CONNECTID", "PULLHEIGHT"],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

BRANCHES[STATE_DOOR_FLAP] = replace(
    BRANCHES[STATE_DOOR],
    value_columns=BRANCHES[STATE_DOOR].value_columns + ["TUER_R"],
)

BRANCHES[STATE_DOOR_DOUBLE] = replace(
    BRANCHES[STATE_DOOR],
    value_columns=BRANCHES[STATE_DOOR].value_columns + [
        "TUER_R", "SEP_INFOLR", "CPINFOR", "FUGE2_FORM",
        "SL_KMS", "SL_TIEFENV", "SL_SAUFLAG", "SL_SBREITE", "SL_SABOBEN", "SL_SABUNT",
        "GROOVE",
    ],
)

BRANCHES[STATE_IMOSDOORSINFO] = Branch(
    label="IMOSDOORSINFO",
    match_table="IMOSDOORSINFO",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=[
        "TYPE", "LANECHANGING", "FRONTABW", "MIDDLEGAP2",
        "SABSTANDOBEN", "SABSTANDUNTEN", "SABSTANDLINKS", "SABSTANDRECHTS",
        "SEINRUECKUNG1", "SEINRUECKUNG2", "SUEBERLAPPUNG", "FRONTAUFTEILUNG",
        "KONSTRART",
        "SBLENDEHOEHE", "SBLENDEEINR", "SBLENDEUEBERSTOBEN",
        "SBLENDEUEBERSTLINKS", "SBLENDEUEBERSTRECHTS", "BLENDEKMS",
        "SITUNAMEOBEN", "SITUNAMEUNTEN",
    ],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

BRANCHES[STATE_IMOSDOORSINGLE] = Branch(
    label="IMOSDOORSINGLE",
    match_table="IMOSDOORSINGLE",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=["BTAUSP", "SITUNAMEGRIFF", "SITUNAMEGRIFF1", "SITUNAMEGRIFF2"],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

BRANCHES[STATE_IMOSDOORSINFO_BIFOLD] = Branch(
    label="IMOSDOORSINFO",
    match_table="IMOSDOORSINFO",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=[
        "TYPE", "FRONTABW",
        "SABSTANDOBEN", "SABSTANDUNTEN", "SABSTANDLINKS", "SABSTANDRECHTS",
        "SEINRUECKUNG1", "SUEBERLAPPUNG",
        "FRONTAUFTRECHTS", "FRONTAUFTLINKS",
        "SITUNAME", "SITUNAMELINKS", "SITUNAMERECHTS",
    ],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

BRANCHES[STATE_IMOSDOORSINGLE_BIFOLD] = Branch(
    label="IMOSDOORSINGLE",
    match_table="IMOSDOORSINGLE",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=["BTAUSP", "SITUNAMEGRIFF", "SITUNAMEGRIFF1", "SITUNAMEGRIFF2"],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

BRANCHES[STATE_IMOSDOORSINFO_FOLDSLIDE] = Branch(
    label="IMOSDOORSINFO",
    match_table="IMOSDOORSINFO",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=[
        "TYPE", "FRONTABW",
        "SABSTANDOBEN", "SABSTANDUNTEN", "SABSTANDLINKS", "SABSTANDRECHTS",
        "SEINRUECKUNG1", "SUEBERLAPPUNG",
        "FRONTAUFTEILUNG",
        "SITUNAME",
    ],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

BRANCHES[STATE_IMOSDOORSINGLE_FOLDSLIDE] = Branch(
    label="IMOSDOORSINGLE",
    match_table="IMOSDOORSINGLE",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=["BTAUSP", "SITUNAMEGRIFF", "SITUNAMEGRIFF1", "SITUNAMEGRIFF2"],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

_TAMBOUR_VALUE_COLS = ["TYPE", "SITUNAME", "USETUERLINKS", "USETUERRECHTS"]

BRANCHES[STATE_IMOSDOORSINFO_TAMBOUR_V] = Branch(
    label="IMOSDOORSINFO",
    match_table="IMOSDOORSINFO",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=_TAMBOUR_VALUE_COLS,
    next_state=STATE_TERMINAL,
    order_columns=[],
)

BRANCHES[STATE_IMOSDOORSINFO_TAMBOUR_H] = replace(
    BRANCHES[STATE_IMOSDOORSINFO_TAMBOUR_V],
)

BRANCHES[STATE_ANGLZONE] = Branch(
    label="anglzone",
    match_table="anglzone",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=["MANINFOTS", "MANINFOBS", "TOPSHELF", "BOTSHELF"],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

BRANCHES[STATE_CABIN] = Branch(
    label="CABIN",
    match_table="CABIN",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=["KONSTTYP", "UEBERST_R", "UEBERST_L", "UEBERST_V", "UEBERST_H", "SHOEHE",
                    "CPINFO", "NUT_ERB", "KMS"],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

BRANCHES[STATE_ANGLZONE_RAIL] = Branch(
    label="anglzone",
    match_table="anglzone",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=["MANINFOTS", "MANINFOBS", "TOPSHELF", "BOTSHELF"],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

BRANCHES[STATE_CABIN_RAIL] = Branch(
    label="CABIN",
    match_table="CABIN",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=["KONSTTYP", "SHOEHE", "CPINFO"],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

BRANCHES[STATE_TRAVERSE_RAIL] = Branch(
    label="TRAVERSE",
    match_table="TRAVERSE",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=["KMS_VORNE", "KMS_HINTEN", "UEBERST_RV", "UEBERST_LV", "SCONDFRON", "STIEF_VORN",
                    "UEBERST_RH", "UEBERST_LH", "SCONDBACK", "STIEF_HINT"],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

BRANCHES[STATE_ANGLZONE_PANEL_SHELF] = Branch(
    label="anglzone",
    match_table="anglzone",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=["MANINFODI", "DIVIDER", "DIVTYPE", "LINDIV1"],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

BRANCHES[STATE_ANGLZONE_RAIL_SHELF] = replace(
    BRANCHES[STATE_ANGLZONE_PANEL_SHELF],
)

STATE_ANGLZONE_FIX_PANEL_SHELF = "ANGLZONE_FIX_PANEL_SHELF"
STATE_ANGLZONE_FIX_RAIL_SHELF  = "ANGLZONE_FIX_RAIL_SHELF"
STATE_CABIN_FIX_PANEL_SHELF    = "CABIN_FIX_PANEL_SHELF"
STATE_CABIN_FIX_RAIL_SHELF     = "CABIN_FIX_RAIL_SHELF"
STATE_TRAVERSE_FIX_RAIL_SHELF  = "TRAVERSE_FIX_RAIL_SHELF"

BRANCHES[STATE_ANGLZONE_FIX_PANEL_SHELF] = replace(
    BRANCHES[STATE_ANGLZONE_PANEL_SHELF],
)

BRANCHES[STATE_ANGLZONE_FIX_RAIL_SHELF] = replace(
    BRANCHES[STATE_ANGLZONE_PANEL_SHELF],
)

BRANCHES[STATE_CABIN_FIX_PANEL_SHELF] = Branch(
    label="CABIN",
    match_table="CABIN",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=["KONSTTYP", "UEBERST_R", "UEBERST_L", "UEBERST_V", "UEBERST_H", "SMINABLOCH",
                    "CPINFO", "NUT_ERB", "KMS"],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

BRANCHES[STATE_CABIN_FIX_RAIL_SHELF] = Branch(
    label="CABIN",
    match_table="CABIN",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=["KONSTTYP", "CPINFO"],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

BRANCHES[STATE_TRAVERSE_FIX_RAIL_SHELF] = replace(
    BRANCHES[STATE_TRAVERSE_RAIL],
)

STATE_ANGLZONE_ADJUSTABLE_SHELF = "ANGLZONE_ADJUSTABLE_SHELF"
STATE_CABIN_ADJUSTABLE_SHELF    = "CABIN_ADJUSTABLE_SHELF"

BRANCHES[STATE_ANGLZONE_ADJUSTABLE_SHELF] = replace(
    BRANCHES[STATE_ANGLZONE_PANEL_SHELF],
)

BRANCHES[STATE_CABIN_ADJUSTABLE_SHELF] = Branch(
    label="CABIN",
    match_table="CABIN",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=["KONSTTYP", "UEBERST_R", "UEBERST_L", "UEBERST_V", "UEBERST_H",
                    "SX_WINKEL", "SY_WINKEL", "CPINFO", "NUT_ERB", "KMS"],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

STATE_ANGLZONE_PARTITION = "ANGLZONE_PARTITION"

BRANCHES[STATE_ANGLZONE_PARTITION] = Branch(
    label="anglzone",
    match_table="anglzone",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=["MANINFODI", "DIVIDER", "DIVTYPE", "HORDEFTYPE",
                    "LINDIV1", "LINDIV2", "SDIVANGLE"],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

STATE_ANGLZONE_SIDE_PARTITION = "ANGLZONE_SIDE_PARTITION"

BRANCHES[STATE_ANGLZONE_SIDE_PARTITION] = replace(
    BRANCHES[STATE_ANGLZONE_PARTITION],
)

STATE_ANGLMACH = "ANGLMACH"

BRANCHES[STATE_ANGLMACH] = Branch(
    label="ANGLMACH",
    match_table="ANGLMACH",
    match_column="ANGLNAME",
    filter_column="INORDER",
    value_columns=["FACTOR", "SDIAMETER", "SDEEPNES", "NAME"],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

STATE_DRAWERZONE = "DRAWERZONE"

BRANCHES[STATE_DRAWERZONE] = Branch(
    label="DRAWERZONE",
    match_table="DRAWERZONE",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=["DIVISION", "BMODEVAR", "ONSETVAR", "FRONTDEF", "FRONTDEFVERT",
                    "INSETFRONT", "INSETBACK", "INSETLEFT", "INSETRIGHT", "INSETTOP", "INSETBOT",
                    "ONSETLEFT", "ONSETRIGHT"],
    next_state=STATE_TERMINAL,
    order_columns=[],
)

STATE_DRAWERSING = "DRAWERSING"

BRANCHES[STATE_DRAWERSING] = Branch(
    label="DRAWERSING",
    match_table="DRAWERSING",
    match_column="NAME",
    filter_column="INORDER",
    value_columns=["FRONTTHK", "INSETFRONT", "INSETBACK", "INSETLEFT", "INSETRIGHT",
                    "INSETTOP", "INSETBOT", "DRMANINFO", "FRONTINFO", "FRONTPARTDEF"],
    next_state=STATE_TERMINAL,
    order_columns=[],
)
