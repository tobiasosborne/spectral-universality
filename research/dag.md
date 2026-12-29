# Claims and dependencies

Generated from [results.toml](db/results.toml). See the [review rules](WORKFLOW.md).
An arrow goes from a prerequisite to the step that uses it.
Independent arguments and diagnostics are listed below the graph.
Open steps indicate missing arguments even if their inputs are established.

```mermaid
flowchart LR
  R1["R1 · Finite contraction<br/>proposed"]
  G1["G1 · Rectangular cover<br/>proposed"]
  T0["T0 · Twist normalization<br/>open"]
  S1["S1 · Conditional inversion<br/>proposed"]
  P2-S["P2-S · Sparse skew inversion<br/>proposed"]
  P6-ARC["P6-ARC · Pure replica table<br/>proposed"]
  P3-TRIPLE["P3-TRIPLE · Replica covers<br/>proposed"]
  P5-DIV["P5-DIV · Divisor calibration<br/>proposed"]
  P4-CLOSED["P4-CLOSED · Closed amplitudes<br/>proposed"]
  P7-X["P7-X · Charged lift<br/>proposed"]
  P1-LOCAL["P1-LOCAL · Local cycle tests<br/>proposed"]
  P7-REM["P7-REM · Polarized removals<br/>proposed"]
  P6-CONE["P6-CONE · Causal gap<br/>proposed"]
  P2-J["P2-J · Local spectral coordinates<br/>proposed"]
  P8-COUNT["P8-COUNT · Certified counts<br/>proposed"]
  P5-GL["P5-GL · Moving endpoint inverse<br/>proposed"]
  P4-HEAT["P4-HEAT · Integral heat spectrum<br/>proposed"]
  P4-ORBIT["P4-ORBIT · Tensor realization<br/>proposed"]
  P5-POLAR["P5-POLAR · Polar interpolation<br/>proposed"]
  P6-FIVE["P6-FIVE · Five pure blocks<br/>proposed"]
  P5-SECTOR["P5-SECTOR · Canonical sectors<br/>proposed"]
  P5-LEVELT["P5-LEVELT · Resonant flags<br/>proposed"]
  P6-PATH["P6-PATH · Fusion path cut<br/>proposed"]
  P4-ANNULUS["P4-ANNULUS · Spherical sewing anomaly<br/>proposed"]
  P4-PROJECTION["P4-PROJECTION · Subnet projection<br/>proposed"]
  P3-PEAK["P3-PEAK · Uniform pencils<br/>proposed"]
  P6-SCALAR["P6-SCALAR · Commutant tests<br/>proposed"]
  P1-CLOCK["P1-CLOCK · Programmed ground state<br/>proposed"]
  P4-NECK["P4-NECK · Near-tangent cylinders<br/>proposed"]
  P2-R["P2-R · Sparse positive moments<br/>proposed"]
  R1 --> P2-R
  P8-RAW["P8-RAW · Shot and size costs<br/>proposed"]
  R1 --> P8-RAW
  T1["T1 · Thermal moments<br/>open"]
  R1 --> T1
  G1 --> T1
  T0 --> T1
  H1["H1 · Hecke average<br/>open"]
  G1 --> H1
  T0 --> H1
  B1["B1 · All genera<br/>open"]
  T0 --> B1
  P2-C["P2-C · Any unbounded orders<br/>proposed"]
  P2-S --> P2-C
  P2-V["P2-V · Virasoro pair inversion<br/>proposed"]
  P2-S --> P2-V
  P6-SEP["P6-SEP · Separable replica state<br/>proposed"]
  P6-ARC --> P6-SEP
  P3-TORUS["P3-TORUS · Torus words<br/>proposed"]
  P3-TRIPLE --> P3-TORUS
  P4-EULER["P4-EULER · Euler ambiguity<br/>proposed"]
  P3-TRIPLE --> P4-EULER
  P3-LIFT["P3-LIFT · Marked lifts<br/>proposed"]
  P3-TRIPLE --> P3-LIFT
  P1-FRAME["P1-FRAME · Vacuum cap and Weyl law<br/>proposed"]
  P3-TRIPLE --> P1-FRAME
  P1-CAL["P1-CAL · Spin phase calibration<br/>proposed"]
  P3-TRIPLE --> P1-CAL
  P3-JOINT["P3-JOINT · Conjugate density<br/>proposed"]
  P3-TRIPLE --> P3-JOINT
  P3-LOW["P3-LOW · Degeneration cost<br/>proposed"]
  P3-TRIPLE --> P3-LOW
  P2-PL["P2-PL · Period enclosures<br/>proposed"]
  P3-TRIPLE --> P2-PL
  P5-AENT["P5-AENT · Airy growth<br/>proposed"]
  P5-DIV --> P5-AENT
  P5-SPARSE["P5-SPARSE · Sparse divisor errors<br/>proposed"]
  P5-DIV --> P5-SPARSE
  P4-RP["P4-RP · Reflection test<br/>proposed"]
  P4-CLOSED --> P4-RP
  P1-RADIAL["P1-RADIAL · Radial contraction<br/>proposed"]
  P1-LOCAL --> P1-RADIAL
  P7-TRUNC["P7-TRUNC · All-charge truncation<br/>proposed"]
  P7-REM --> P7-TRUNC
  P7-FR["P7-FR · Freezing and pole control<br/>proposed"]
  P7-REM --> P7-FR
  P6-NET["P6-NET · Vacuum net<br/>proposed"]
  P6-CONE --> P6-NET
  P8-WIND["P8-WIND · Rational counting<br/>proposed"]
  P8-COUNT --> P8-WIND
  P8-LOW["P8-LOW · Sharp moment budgets<br/>proposed"]
  P8-COUNT --> P8-LOW
  P4-PROJECT["P4-PROJECT · Energy contractions<br/>proposed"]
  P4-HEAT --> P4-PROJECT
  P8-ORBIT["P8-ORBIT · Stable tensor orbits<br/>proposed"]
  P4-ORBIT --> P8-ORBIT
  P4-CHANNEL["P4-CHANNEL · Charged multiplication<br/>proposed"]
  P4-ORBIT --> P4-CHANNEL
  P5-PII["P5-PII · Painlevé pole inverse<br/>proposed"]
  P5-POLAR --> P5-PII
  P5-DIV --> P5-PII
  P5-PIV["P5-PIV · Painlevé IV fibres<br/>proposed"]
  P5-POLAR --> P5-PIV
  P5-DIV --> P5-PIV
  P6-GAP["P6-GAP · Gapped spin obstruction<br/>proposed"]
  P6-FIVE --> P6-GAP
  R1 --> P6-GAP
  P5-SCH["P5-SCH · Schlesinger jets<br/>proposed"]
  P5-LEVELT --> P5-SCH
  P6-SPIN["P6-SPIN · Fixed spin penalty<br/>proposed"]
  P6-PATH --> P6-SPIN
  P4-HEIGHT["P4-HEIGHT · Height marking<br/>proposed"]
  P6-PATH --> P4-HEIGHT
  P4-PROJECTION --> P4-HEIGHT
  P6-CHIRAL["P6-CHIRAL · Chiral scalar test<br/>proposed"]
  P6-SCALAR --> P6-CHIRAL
  P1-PROGRAM["P1-PROGRAM · Cycle powers and data<br/>proposed"]
  P1-CLOCK --> P1-PROGRAM
  P2-A["P2-A · Rational twist kernel<br/>proposed"]
  P2-R --> P2-A
  P2-M["P2-M · Replica continuation<br/>proposed"]
  P2-R --> P2-M
  S2["S2 · Finite precision<br/>open"]
  T1 --> S2
  S1 --> S2
  U1["U1 · Reconstruction<br/>open"]
  B1 --> U1
  P2-F["P2-F · Finite replica obstruction<br/>proposed"]
  P2-J --> P2-F
  P2-C --> P2-F
  P2-N["P2-N · Null relations and gaps<br/>proposed"]
  P2-V --> P2-N
  P3-TNET["P3-TNET · Torus degree<br/>proposed"]
  P3-TORUS --> P3-TNET
  P3-NET["P3-NET · Marked approximation<br/>proposed"]
  P3-TRIPLE --> P3-NET
  P3-TORUS --> P3-NET
  P2-D["P2-D · Rotated heat determinants<br/>proposed"]
  P2-R --> P2-D
  P3-TORUS --> P2-D
  P2-K["P2-K · Rectangular counterexample<br/>proposed"]
  R1 --> P2-K
  P3-TORUS --> P2-K
  P2-T["P2-T · Positive finite rows<br/>proposed"]
  R1 --> P2-T
  P3-TORUS --> P2-T
  P2-E["P2-E · Vacuum and frame<br/>proposed"]
  P2-S --> P2-E
  P3-TORUS --> P2-E
  P3-HECKE["P3-HECKE · Torus transfer<br/>proposed"]
  P3-TORUS --> P3-HECKE
  P3-LIFT --> P3-HECKE
  P1-HOLES["P1-HOLES · Collar errors<br/>proposed"]
  P1-FRAME --> P1-HOLES
  P3-BOUNDED["P3-BOUNDED · Thick representative<br/>proposed"]
  P3-LOW --> P3-BOUNDED
  P5-TILT["P5-TILT · Airy trace inverse<br/>proposed"]
  P5-AENT --> P5-TILT
  P7-SAD["P7-SAD · Polarized edge saddle<br/>proposed"]
  P7-REM --> P7-SAD
  P5-AENT --> P7-SAD
  P5-POS["P5-POS · Airy positivity<br/>proposed"]
  P5-AENT --> P5-POS
  P7-KDV["P7-KDV · KdV spectral additions<br/>proposed"]
  P5-AENT --> P7-KDV
  P7-JUMP["P7-JUMP · Rank-two Airy transport<br/>proposed"]
  P5-AENT --> P7-JUMP
  P5-HANKEL["P5-HANKEL · Hankel square inverse<br/>proposed"]
  P5-DIV --> P5-HANKEL
  P5-SPARSE --> P5-HANKEL
  P4-MW["P4-MW · Functorial application<br/>proposed"]
  P4-CLOSED --> P4-MW
  P4-RP --> P4-MW
  P7-STAT["P7-STAT · XXZ reservoir identity<br/>proposed"]
  P7-REM --> P7-STAT
  P7-FR --> P7-STAT
  P6-EXT["P6-EXT · Partial realization<br/>proposed"]
  P6-NET --> P6-EXT
  P6-CONE --> P6-EXT
  P8-COST["P8-COST · Sharp rectangular costs<br/>proposed"]
  P8-LOW --> P8-COST
  P8-RAW --> P8-COST
  R1 --> P8-COST
  P4-SEW["P4-SEW · Sewing construction<br/>proposed"]
  P4-HEAT --> P4-SEW
  P4-PROJECT --> P4-SEW
  P4-ORBIT --> P4-SEW
  P8-DEG["P8-DEG · Optimal invariant degree<br/>proposed"]
  P8-ORBIT --> P8-DEG
  P8-WIND --> P8-DEG
  P8-RAW --> P8-DEG
  P4-CATEGORY["P4-CATEGORY · Oriented modules<br/>proposed"]
  P4-CHANNEL --> P4-CATEGORY
  P5-FN["P5-FN · Pole to Stokes inverse<br/>proposed"]
  P5-PII --> P5-FN
  P5-SECTOR --> P5-FN
  P5-LEVELT --> P5-FN
  P5-CUBIC["P5-CUBIC · Cubic oscillator fibre<br/>proposed"]
  P5-PII --> P5-CUBIC
  P5-POLAR --> P5-CUBIC
  P5-SECTOR --> P5-CUBIC
  P5-SHARE["P5-SHARE · Pole sharing<br/>proposed"]
  P5-PII --> P5-SHARE
  P5-PIV --> P5-SHARE
  P5-DIV --> P5-SHARE
  P5-LOC["P5-LOC · Divisor range tests<br/>proposed"]
  P5-POLAR --> P5-LOC
  P5-PII --> P5-LOC
  P5-PIV --> P5-LOC
  P6-CUT["P6-CUT · Transport on supports<br/>proposed"]
  P6-PATH --> P6-CUT
  P6-FIVE --> P6-CUT
  P6-GAP --> P6-CUT
  P5-FUCH["P5-FUCH · Scalar Fuchsian inverse<br/>proposed"]
  P5-SCH --> P5-FUCH
  P6-INDEX["P6-INDEX · Sector ceiling<br/>proposed"]
  P6-CHIRAL --> P6-INDEX
  P6-SCALAR --> P6-INDEX
  P2-Q["P2-Q · Two twists per height<br/>proposed"]
  P2-A --> P2-Q
  P2-R --> P2-Q
  P3-TORUS --> P2-Q
  P2-O["P2-O · Orientation and phase<br/>proposed"]
  P2-S --> P2-O
  P2-F --> P2-O
  P2-Y["P2-Y · Marked symmetry traces<br/>proposed"]
  P2-S --> P2-Y
  P2-A --> P2-Y
  P2-V --> P2-Y
  P2-F --> P2-Y
  P2-STABLE["P2-STABLE · Sparse inverse stability<br/>proposed"]
  P2-S --> P2-STABLE
  P2-F --> P2-STABLE
  P3-COLLAR["P3-COLLAR · Common real seams<br/>proposed"]
  P3-TRIPLE --> P3-COLLAR
  P3-TORUS --> P3-COLLAR
  P3-NET --> P3-COLLAR
  P3-SPHERE["P3-SPHERE · Sphere comparison<br/>proposed"]
  P3-NET --> P3-SPHERE
  P3-TRIPLE --> P3-SPHERE
  P4-EULER --> P3-SPHERE
  P1-REFINE["P1-REFINE · One open substitution<br/>proposed"]
  P1-LOCAL --> P1-REFINE
  P3-TRIPLE --> P1-REFINE
  P3-TORUS --> P1-REFINE
  P3-NET --> P1-REFINE
  P3-THICK["P3-THICK · Intrinsic degree<br/>proposed"]
  P3-PEAK --> P3-THICK
  P3-NET --> P3-THICK
  P3-TORUS --> P3-THICK
  P2-H["P2-H · Unique qubit parents<br/>proposed"]
  P2-K --> P2-H
  P2-P["P2-P · Compatible heat spectra<br/>proposed"]
  P2-T --> P2-P
  P2-R --> P2-P
  P3-TRANSFER["P3-TRANSFER · All-genus transfer<br/>proposed"]
  P3-LIFT --> P3-TRANSFER
  P3-NET --> P3-TRANSFER
  P3-HECKE --> P3-TRANSFER
  P1-SEW["P1-SEW · Microscopic sewing<br/>proposed"]
  P1-LOCAL --> P1-SEW
  P1-RADIAL --> P1-SEW
  P1-FRAME --> P1-SEW
  P1-HOLES --> P1-SEW
  P3-TRIPLE --> P1-SEW
  P1-BLOCK["P1-BLOCK · Open strip truncation<br/>proposed"]
  P1-FRAME --> P1-BLOCK
  P1-HOLES --> P1-BLOCK
  P3-CORRECT["P3-CORRECT · Uniform correction<br/>proposed"]
  P3-BOUNDED --> P3-CORRECT
  P7-EDGE["P7-EDGE · XXZ charged moments<br/>proposed"]
  P7-X --> P7-EDGE
  P7-REM --> P7-EDGE
  P7-TRUNC --> P7-EDGE
  P7-SAD --> P7-EDGE
  P5-AIRY["P5-AIRY · One-coupling inverse<br/>proposed"]
  P5-AENT --> P5-AIRY
  P5-GL --> P5-AIRY
  P5-TILT --> P5-AIRY
  P5-POS --> P5-AIRY
  P5-SPARSE --> P5-AIRY
  P7-RANK["P7-RANK · Cauchy numerator rank<br/>proposed"]
  P5-AENT --> P7-RANK
  P5-POS --> P7-RANK
  P7-JUMP --> P7-RANK
  P5-RH["P5-RH · Continuous jump inverse<br/>proposed"]
  P5-HANKEL --> P5-RH
  P5-CROSS["P5-CROSS · Multiple real crossings<br/>proposed"]
  P5-HANKEL --> P5-CROSS
  P8-SEP["P8-SEP · Separated degeneracies<br/>proposed"]
  P8-COUNT --> P8-SEP
  P8-WIND --> P8-SEP
  P8-LOW --> P8-SEP
  P8-COST --> P8-SEP
  P4-CIRCLE["P4-CIRCLE · Rotations and cap<br/>proposed"]
  P4-CLOSED --> P4-CIRCLE
  P4-RP --> P4-CIRCLE
  P4-SEW --> P4-CIRCLE
  P5-QUART["P5-QUART · Quartic oscillator fibre<br/>proposed"]
  P5-FN --> P5-QUART
  P5-PII --> P5-QUART
  P5-SECTOR --> P5-QUART
  P5-LEVELT --> P5-QUART
  P7-RINGS["P7-RINGS · Polar annulus inverse<br/>proposed"]
  P5-CUBIC --> P7-RINGS
  P6-FIBER["P6-FIBER · Fiber obstruction<br/>proposed"]
  P6-CUT --> P6-FIBER
  P6-PATH --> P6-FIBER
  P6-SPIN --> P6-FIBER
  P6-GAP --> P6-FIBER
  P6-MARK["P6-MARK · Marked center test<br/>proposed"]
  P6-SCALAR --> P6-MARK
  P6-CHIRAL --> P6-MARK
  P6-INDEX --> P6-MARK
  P2-G["P2-G · Unknown twist factors<br/>proposed"]
  P2-S --> P2-G
  P2-O --> P2-G
  P2-R --> P2-G
  P1-RP["P1-RP · Spin reflection positivity<br/>proposed"]
  P1-CAL --> P1-RP
  P3-TRIPLE --> P1-RP
  P3-NET --> P1-RP
  P3-COLLAR --> P1-RP
  P4-CLOSED --> P1-RP
  P4-RP --> P1-RP
  P3-ANNULI["P3-ANNULI · Disc replacements<br/>proposed"]
  P3-COLLAR --> P3-ANNULI
  P3-NET --> P3-ANNULI
  P3-GRAPH["P3-GRAPH · Dessin transports<br/>proposed"]
  P3-TRIPLE --> P3-GRAPH
  P3-NET --> P3-GRAPH
  P3-SPHERE --> P3-GRAPH
  P1-PLANE["P1-PLANE · Planar spin criterion<br/>proposed"]
  P1-REFINE --> P1-PLANE
  P3-TRIPLE --> P1-PLANE
  P2-U["P2-U · Torus-only recognition<br/>proposed"]
  P2-P --> P2-U
  P2-V --> P2-U
  P3-FLAG["P3-FLAG · Marked flag freedom<br/>proposed"]
  P3-TRANSFER --> P3-FLAG
  P3-NECK["P3-NECK · Neck coefficients<br/>proposed"]
  P1-FRAME --> P3-NECK
  P3-TRANSFER --> P3-NECK
  P3-LIFT --> P3-NECK
  P3-NET --> P3-NECK
  P1-LIFT["P1-LIFT · Unramified normalization<br/>proposed"]
  P1-SEW --> P1-LIFT
  P1-FRAME --> P1-LIFT
  P3-LIFT --> P1-LIFT
  P1-SHAPE["P1-SHAPE · Collisions<br/>proposed"]
  P1-FRAME --> P1-SHAPE
  P1-SEW --> P1-SHAPE
  P3-TRIPLE --> P1-SHAPE
  R1 --> P1-SHAPE
  P7-PAIR["P7-PAIR · XXZ pair correction<br/>proposed"]
  P7-EDGE --> P7-PAIR
  P7-TRUNC --> P7-PAIR
  P7-SAD --> P7-PAIR
  P5-GAUGE["P5-GAUGE · Rational gauge criterion<br/>proposed"]
  P5-RH --> P5-GAUGE
  P8-POST["P8-POST · Local cluster certificate<br/>proposed"]
  P8-WIND --> P8-POST
  P8-COUNT --> P8-POST
  P8-SEP --> P8-POST
  P8-SPIN["P8-SPIN · Stable spin grids<br/>proposed"]
  P8-COUNT --> P8-SPIN
  P8-WIND --> P8-SPIN
  P8-SEP --> P8-SPIN
  P8-RAW --> P8-SPIN
  P3-TORUS --> P8-SPIN
  P2-A --> P8-SPIN
  P4-FIELD["P4-FIELD · State insertions<br/>proposed"]
  P4-CIRCLE --> P4-FIELD
  P4-SEW --> P4-FIELD
  P6-COLLAR["P6-COLLAR · Joint marked sewing<br/>proposed"]
  P4-SEW --> P6-COLLAR
  P4-CIRCLE --> P6-COLLAR
  P6-NET --> P6-COLLAR
  P6-CONE --> P6-COLLAR
  P4-SPAN["P4-SPAN · Invariant preparations<br/>proposed"]
  P4-SEW --> P4-SPAN
  P4-PROJECT --> P4-SPAN
  P4-ORBIT --> P4-SPAN
  P4-CIRCLE --> P4-SPAN
  P8-NET["P8-NET · Calibrated surface interpolation<br/>proposed"]
  P3-NET --> P8-NET
  P4-CIRCLE --> P8-NET
  P4-ANNULUS --> P8-NET
  P8-TILE["P8-TILE · Exact four-point covers<br/>proposed"]
  P3-TORUS --> P8-TILE
  P3-TRIPLE --> P8-TILE
  P4-CIRCLE --> P8-TILE
  P1-FRAME --> P8-TILE
  P7-NLS["P7-NLS · Transfer of NLS spikes<br/>proposed"]
  P7-RINGS --> P7-NLS
  P5-CUBIC --> P7-NLS
  P6-GAPPED["P6-GAPPED · Gapped realization<br/>proposed"]
  P6-FIBER --> P6-GAPPED
  P6-PATH --> P6-GAPPED
  P6-ALIGN["P6-ALIGN · Compatible cuts<br/>proposed"]
  P6-PATH --> P6-ALIGN
  P6-FIVE --> P6-ALIGN
  P6-CUT --> P6-ALIGN
  P6-FIBER --> P6-ALIGN
  P6-QTEST["P6-QTEST · Extension products<br/>proposed"]
  P6-MARK --> P6-QTEST
  P3-LOG["P3-LOG · Logarithmic accuracy<br/>proposed"]
  P3-ANNULI --> P3-LOG
  P3-COLLAR --> P3-LOG
  P3-NET --> P3-LOG
  P3-COST["P3-COST · Sharp degeneration order<br/>proposed"]
  P3-LOW --> P3-COST
  P3-BOUNDED --> P3-COST
  P3-CORRECT --> P3-COST
  P3-PEAK --> P3-COST
  P3-THICK --> P3-COST
  P3-NET --> P3-COST
  P3-GRAPH --> P3-COST
  P2-B["P2-B · Sparse recognition menu<br/>proposed"]
  P2-T --> P2-B
  P2-A --> P2-B
  P2-P --> P2-B
  P2-U --> P2-B
  P3-FREE["P3-FREE · Free transfer algebra<br/>proposed"]
  P3-TRANSFER --> P3-FREE
  P3-FLAG --> P3-FREE
  P3-NET --> P3-FREE
  P1-THERM["P1-THERM · Thermal sewing<br/>proposed"]
  P1-SEW --> P1-THERM
  P1-LIFT --> P1-THERM
  P1-RADIAL --> P1-THERM
  P1-CAL --> P1-THERM
  R1 --> P1-THERM
  G1 --> P1-THERM
  P3-TORUS --> P1-THERM
  P7-PAR["P7-PAR · Finite-time parity difference<br/>proposed"]
  P7-PAIR --> P7-PAR
  P7-EDGE --> P7-PAR
  P7-TRUNC --> P7-PAR
  P7-X --> P7-PAR
  P5-AENT --> P7-PAR
  P7-SECT["P7-SECT · Rare quantum sectors<br/>proposed"]
  P7-REM --> P7-SECT
  P7-STAT --> P7-SECT
  P7-SAD --> P7-SECT
  P7-PAIR --> P7-SECT
  P5-HIER["P5-HIER · Hierarchy inverse<br/>proposed"]
  P5-HANKEL --> P5-HIER
  P5-RH --> P5-HIER
  P5-GAUGE --> P5-HIER
  P5-SECTOR --> P5-HIER
  P5-CROSS --> P5-HIER
  P8-CIRCLE["P8-CIRCLE · Finite circle experiment<br/>proposed"]
  P8-SPIN --> P8-CIRCLE
  P8-COUNT --> P8-CIRCLE
  P8-SEP --> P8-CIRCLE
  P8-RAW --> P8-CIRCLE
  P8-COST --> P8-CIRCLE
  P8-LOW --> P8-CIRCLE
  P2-R --> P8-CIRCLE
  P2-N --> P8-CIRCLE
  P3-HECKE --> P8-CIRCLE
  P4-SPIN["P4-SPIN · Spin to sewing<br/>proposed"]
  P1-CAL --> P4-SPIN
  P1-RP --> P4-SPIN
  P3-COLLAR --> P4-SPIN
  P4-CLOSED --> P4-SPIN
  P4-SEW --> P4-SPIN
  P4-CIRCLE --> P4-SPIN
  P4-FIELD --> P4-SPIN
  P4-OPE["P4-OPE · Convergent field products<br/>proposed"]
  P4-FIELD --> P4-OPE
  P4-CIRCLE --> P4-OPE
  P4-SEW --> P4-OPE
  P7-CALC["P7-CALC · Marked protocol functor<br/>proposed"]
  P3-LIFT --> P7-CALC
  P3-COLLAR --> P7-CALC
  P4-SEW --> P7-CALC
  P4-CIRCLE --> P7-CALC
  P4-FIELD --> P7-CALC
  P5-DIV --> P7-CALC
  P6-COLLAR --> P7-CALC
  P8-MESH["P8-MESH · Optimal cap data<br/>proposed"]
  P8-NET --> P8-MESH
  P8-DEG --> P8-MESH
  P8-WORD["P8-WORD · Four-point word algorithm<br/>proposed"]
  P8-TILE --> P8-WORD
  P3-TRIPLE --> P8-WORD
  P6-SECT["P6-SECT · Two spin readings<br/>proposed"]
  P6-PATH --> P6-SECT
  P6-GAPPED --> P6-SECT
  P6-NORMAL["P6-NORMAL · Four-block form<br/>proposed"]
  P6-ALIGN --> P6-NORMAL
  P6-PATH --> P6-NORMAL
  P6-CUT --> P6-NORMAL
  P6-FIBER --> P6-NORMAL
  P6-GAPPED --> P6-NORMAL
  P6-ORIENT["P6-ORIENT · Oriented chiral extension<br/>proposed"]
  P6-MARK --> P6-ORIENT
  P6-QTEST --> P6-ORIENT
  P6-CHIRAL --> P6-ORIENT
  P3-BOSON["P3-BOSON · Bosonic separation<br/>proposed"]
  P3-TRANSFER --> P3-BOSON
  P3-FREE --> P3-BOSON
  P1-GRID["P1-GRID · One qubit sequence<br/>proposed"]
  P1-BLOCK --> P1-GRID
  P1-FRAME --> P1-GRID
  P1-HOLES --> P1-GRID
  P1-SHAPE --> P1-GRID
  P3-TRIPLE --> P1-GRID
  P1-LIFT --> P1-GRID
  P1-THERM --> P1-GRID
  P1-TEST["P1-TEST · Low-degree exclusion<br/>proposed"]
  P1-CAL --> P1-TEST
  P1-LOCAL --> P1-TEST
  P1-SEW --> P1-TEST
  P1-FRAME --> P1-TEST
  P1-THERM --> P1-TEST
  P2-K --> P1-TEST
  P2-H --> P1-TEST
  P1-UNIFORM["P1-UNIFORM · Uniform lift bounds<br/>proposed"]
  P2-T --> P1-UNIFORM
  R1 --> P1-UNIFORM
  P1-THERM --> P1-UNIFORM
  P7-X1["P7-X1 · XXZ physical transfer<br/>proposed"]
  P7-STAT --> P7-X1
  P7-REM --> P7-X1
  P7-SAD --> P7-X1
  P7-TRUNC --> P7-X1
  P7-EDGE --> P7-X1
  P7-X --> P7-X1
  P7-PAR --> P7-X1
  P7-RPAR["P7-RPAR · Rare parity asymptotic<br/>proposed"]
  P7-SECT --> P7-RPAR
  P7-STAT --> P7-RPAR
  P7-SAD --> P7-RPAR
  P7-TRUNC --> P7-RPAR
  P7-EDGE --> P7-RPAR
  P7-X --> P7-RPAR
  P7-UB["P7-UB · Cauchy cancellation<br/>proposed"]
  P7-STAT --> P7-UB
  P7-SAD --> P7-UB
  P7-EDGE --> P7-UB
  P7-SECT --> P7-UB
  P5-GFUN["P5-GFUN · Uniform gap phase<br/>proposed"]
  P5-RH --> P5-GFUN
  P5-HIER --> P5-GFUN
  P5-ASYM["P5-ASYM · Hierarchy tail rigidity<br/>proposed"]
  P5-HIER --> P5-ASYM
  P8-SEW["P8-SEW · Noisy graded sewing<br/>proposed"]
  P4-SEW --> P8-SEW
  P4-CIRCLE --> P8-SEW
  P8-CIRCLE --> P8-SEW
  P8-COUNT --> P8-SEW
  P8-SEP --> P8-SEW
  P8-LOW --> P8-SEW
  P8-NORM["P8-NORM · Exterior norm witness<br/>proposed"]
  P8-NET --> P8-NORM
  P8-CIRCLE --> P8-NORM
  P3-COLLAR --> P8-NORM
  P3-TRIPLE --> P8-NORM
  P4-SEW --> P8-NORM
  P4-DEFECT["P4-DEFECT · Marked operations<br/>proposed"]
  P4-SPIN --> P4-DEFECT
  P4-SEW --> P4-DEFECT
  P4-MOBIUS["P4-MOBIUS · Positive light energies<br/>proposed"]
  P4-CIRCLE --> P4-MOBIUS
  P4-FIELD --> P4-MOBIUS
  P4-OPE --> P4-MOBIUS
  P7-CP["P7-CP · Boundary channels<br/>proposed"]
  P7-CALC --> P7-CP
  P6-COLLAR --> P7-CP
  P7-CONF["P7-CONF · Controlled confluence<br/>proposed"]
  P7-CALC --> P7-CONF
  P5-SECTOR --> P7-CONF
  P5-DIV --> P7-CONF
  P6-JOINTGAP["P6-JOINTGAP · Joint gap obstruction<br/>proposed"]
  P6-SECT --> P6-JOINTGAP
  P6-NORMAL --> P6-JOINTGAP
  P6-ALIGN --> P6-JOINTGAP
  P6-GAPPED --> P6-JOINTGAP
  P6-SPIN --> P6-JOINTGAP
  P6-GAP --> P6-JOINTGAP
  P3-PRODUCT["P3-PRODUCT · Closed products<br/>proposed"]
  P3-BOSON --> P3-PRODUCT
  P2-I["P2-I · First orientation signal<br/>proposed"]
  P3-TRIPLE --> P2-I
  P3-BOSON --> P2-I
  P1-MOVE["P1-MOVE · Disjoint collisions<br/>proposed"]
  P1-GRID --> P1-MOVE
  P1-BLOCK --> P1-MOVE
  P1-FRAME --> P1-MOVE
  P1-SHAPE --> P1-MOVE
  P3-TRIPLE --> P1-MOVE
  P3-NET --> P1-MOVE
  P7-RARE["P7-RARE · Exponential parity signal<br/>proposed"]
  P7-X1 --> P7-RARE
  P7-PAR --> P7-RARE
  P7-PAIR --> P7-RARE
  P7-EDGE --> P7-RARE
  P7-SAD --> P7-RARE
  P7-TRUNC --> P7-RARE
  P7-FLOW["P7-FLOW · Crossover in KdV time<br/>proposed"]
  P7-X1 --> P7-FLOW
  P7-KDV --> P7-FLOW
  P5-AENT --> P7-FLOW
  P5-AIRY --> P7-FLOW
  P5-MATCH["P5-MATCH · Airy endpoint correction<br/>proposed"]
  P5-GFUN --> P5-MATCH
  P8-SEWLOW["P8-SEWLOW · Sharp seam costs<br/>proposed"]
  P8-SEW --> P8-SEWLOW
  P8-LOW --> P8-SEWLOW
  P8-RAW --> P8-SEWLOW
  P8-CIRCLE --> P8-SEWLOW
  P8-SEP --> P8-SEWLOW
  P8-CAL["P8-CAL · Finite frame costs<br/>proposed"]
  P1-CAL --> P8-CAL
  P8-NET --> P8-CAL
  P8-NORM --> P8-CAL
  P3-SPHERE --> P8-CAL
  R1 --> P8-CAL
  P8-RAW --> P8-CAL
  P1-THERM --> P8-CAL
  P2-T --> P8-CAL
  P2-U --> P8-CAL
  P2-H --> P8-CAL
  P2-K --> P8-CAL
  P4-CHARGE["P4-CHARGE · Unique Weyl coefficient<br/>proposed"]
  P4-SPIN --> P4-CHARGE
  P3-TORUS --> P4-CHARGE
  P3-LIFT --> P4-CHARGE
  P4-CIRCLE --> P4-CHARGE
  P4-MOBIUS --> P4-CHARGE
  P2-R --> P4-CHARGE
  R1 --> P4-CHARGE
  P4-JET["P4-JET · Coordinate generators<br/>proposed"]
  P4-MOBIUS --> P4-JET
  P4-OPE --> P4-JET
  P4-FIELD --> P4-JET
  P4-INDEX["P4-INDEX · Index obstruction<br/>proposed"]
  P4-CIRCLE --> P4-INDEX
  P4-MOBIUS --> P4-INDEX
  P7-FUSE["P7-FUSE · Marked fusion residues<br/>proposed"]
  P7-CALC --> P7-FUSE
  P7-CP --> P7-FUSE
  P4-SEW --> P7-FUSE
  P4-OPE --> P7-FUSE
  P7-PULSE["P7-PULSE · Pulse confluence<br/>proposed"]
  P7-CONF --> P7-PULSE
  P3-ACTION["P3-ACTION · Arithmetic obstruction<br/>proposed"]
  P3-TRIPLE --> P3-ACTION
  P3-LIFT --> P3-ACTION
  P3-PRODUCT --> P3-ACTION
  P3-JOINT --> P3-ACTION
  P2-NINE["P2-NINE · Nine-copy orientation<br/>proposed"]
  P2-I --> P2-NINE
  P2-PL --> P2-NINE
  P3-TRIPLE --> P2-NINE
  P3-BOSON --> P2-NINE
  P2-UNIFORM["P2-UNIFORM · Orientation on uniform lifts<br/>proposed"]
  P3-TORUS --> P2-UNIFORM
  P3-TRIPLE --> P2-UNIFORM
  P3-BOSON --> P2-UNIFORM
  P2-I --> P2-UNIFORM
  P1-SLOTS["P1-SLOTS · All qubit cuts<br/>proposed"]
  P1-GRID --> P1-SLOTS
  P1-MOVE --> P1-SLOTS
  P1-BLOCK --> P1-SLOTS
  P1-LOCAL --> P1-SLOTS
  P1-SHAPE --> P1-SLOTS
  P1-THERM --> P1-SLOTS
  P1-CAL --> P1-SLOTS
  P7-DIL["P7-DIL · Scale motion of poles<br/>proposed"]
  P7-JUMP --> P7-DIL
  P7-CONF --> P7-DIL
  P7-KDV --> P7-DIL
  P7-FLOW --> P7-DIL
  P7-X1 --> P7-DIL
  P7-SAD --> P7-DIL
  P7-EDGE --> P7-DIL
  P5-GAPDER["P5-GAPDER · Gap variations<br/>proposed"]
  P5-GFUN --> P5-GAPDER
  P5-MATCH --> P5-GAPDER
  P5-RH --> P5-GAPDER
  P5-HANKEL --> P5-GAPDER
  P4-SELECT["P4-SELECT · Trial selection<br/>proposed"]
  P1-REFINE --> P4-SELECT
  P1-PLANE --> P4-SELECT
  P1-RP --> P4-SELECT
  P1-CAL --> P4-SELECT
  P4-SPIN --> P4-SELECT
  P4-CHARGE --> P4-SELECT
  P4-VIR["P4-VIR · Virasoro pair<br/>proposed"]
  P4-CIRCLE --> P4-VIR
  P4-FIELD --> P4-VIR
  P4-OPE --> P4-VIR
  P4-MOBIUS --> P4-VIR
  P4-JET --> P4-VIR
  P4-ANNULUS --> P4-VIR
  P1-GROUND["P1-GROUND · Ground states and dynamics<br/>proposed"]
  P1-BLOCK --> P1-GROUND
  P1-GRID --> P1-GROUND
  P1-MOVE --> P1-GROUND
  P1-SLOTS --> P1-GROUND
  P1-CLOCK --> P1-GROUND
  P1-PROGRAM --> P1-GROUND
  P1-SHAPE --> P1-GROUND
  P1-CAL --> P1-GROUND
  P1-LIFT --> P1-GROUND
  P1-THERM --> P1-GROUND
  P5-CONST["P5-CONST · Higher gap constant<br/>proposed"]
  P5-GFUN --> P5-CONST
  P5-GAPDER --> P5-CONST
  P5-RH --> P5-CONST
  P4-WARD["P4-WARD · Ward identities<br/>proposed"]
  P4-FIELD --> P4-WARD
  P4-OPE --> P4-WARD
  P4-MOBIUS --> P4-WARD
  P4-JET --> P4-WARD
  P4-VIR --> P4-WARD
  P2-L["P2-L · Agreement of circle routes<br/>proposed"]
  P2-P --> P2-L
  P2-U --> P2-L
  P2-T --> P2-L
  P2-C --> P2-L
  P2-V --> P2-L
  P1-THERM --> P2-L
  P3-TORUS --> P2-L
  P4-SPIN --> P2-L
  P4-CIRCLE --> P2-L
  P4-CHARGE --> P2-L
  P4-MOBIUS --> P2-L
  P4-VIR --> P2-L
  P8-CHART["P8-CHART · One product tensor<br/>proposed"]
  P8-TILE --> P8-CHART
  P4-FIELD --> P8-CHART
  P4-OPE --> P8-CHART
  P4-MOBIUS --> P8-CHART
  P4-JET --> P8-CHART
  P4-VIR --> P8-CHART
  P4-CIRCLE --> P8-CHART
  P4-STRESS["P4-STRESS · Stress fields<br/>proposed"]
  P4-CIRCLE --> P4-STRESS
  P4-MOBIUS --> P4-STRESS
  P4-OPE --> P4-STRESS
  P4-VIR --> P4-STRESS
  P4-WARD --> P4-STRESS
  P4-SMEAR["P4-SMEAR · Smeared fields<br/>proposed"]
  P4-CIRCLE --> P4-SMEAR
  P4-MOBIUS --> P4-SMEAR
  P4-OPE --> P4-SMEAR
  P4-JET --> P4-SMEAR
  P4-VIR --> P4-SMEAR
  P4-WARD --> P4-SMEAR
  P2-Z["P2-Z · Sector mixing<br/>proposed"]
  P2-Y --> P2-Z
  P2-L --> P2-Z
  P2-R --> P2-Z
  P2-F --> P2-Z
  P8-RATIO["P8-RATIO · Product normalization<br/>proposed"]
  P8-TILE --> P8-RATIO
  P8-CHART --> P8-RATIO
  P8-SEW --> P8-RATIO
  P8-CAL --> P8-RATIO
  P1-FRAME --> P8-RATIO
  P1-SEW --> P8-RATIO
  P1-CAL --> P8-RATIO
  P4-SEW --> P8-RATIO
  P4-WEAK["P4-WEAK · Weak locality<br/>proposed"]
  P4-SMEAR --> P4-WEAK
  P4-WARD --> P4-WEAK
  P4-OPE --> P4-WEAK
  P4-JET --> P4-WEAK
  P4-MOBIUS --> P4-WEAK
  P4-PROJECT --> P4-WEAK
  P4-WINDOW["P4-WINDOW · Polynomial field bound<br/>proposed"]
  P4-CLOSED --> P4-WINDOW
  P4-SEW --> P4-WINDOW
  P4-CIRCLE --> P4-WINDOW
  P4-FIELD --> P4-WINDOW
  P4-OPE --> P4-WINDOW
  P4-MOBIUS --> P4-WINDOW
  P4-PROJECT --> P4-WINDOW
  P4-SMEAR --> P4-WINDOW
  P4-JET --> P4-WINDOW
  P4-NECK --> P4-WINDOW
  P8-BLOCK["P8-BLOCK · Uniform growing products<br/>proposed"]
  P1-BLOCK --> P8-BLOCK
  P1-GRID --> P8-BLOCK
  P1-HOLES --> P8-BLOCK
  P1-LIFT --> P8-BLOCK
  P8-TILE --> P8-BLOCK
  P8-RATIO --> P8-BLOCK
  P8-CAL --> P8-BLOCK
  P3-TORUS --> P8-BLOCK
  P4-GRAPH["P4-GRAPH · Graph locality test<br/>proposed"]
  P4-SMEAR --> P4-GRAPH
  P4-WEAK --> P4-GRAPH
  P4-MOBIUS --> P4-GRAPH
  P6-NET --> P4-GRAPH
  P8-PRODUCT["P8-PRODUCT · Certified scaling data<br/>proposed"]
  P8-CIRCLE --> P8-PRODUCT
  P8-TILE --> P8-PRODUCT
  P8-CHART --> P8-PRODUCT
  P8-RATIO --> P8-PRODUCT
  P8-BLOCK --> P8-PRODUCT
  P8-ORBIT --> P8-PRODUCT
  P8-DEG --> P8-PRODUCT
  P8-SEW --> P8-PRODUCT
  P8-WORD --> P8-PRODUCT
  P8-RAW --> P8-PRODUCT
  P8-WIND --> P8-PRODUCT
  P8-SEP --> P8-PRODUCT
  P8-SPIN --> P8-PRODUCT
  P1-LIFT --> P8-PRODUCT
  P4-SECTORS["P4-SECTORS · Oriented sector transport<br/>proposed"]
  P4-GRAPH --> P4-SECTORS
  P6-COLLAR --> P4-SECTORS
  P4-PROJECTION --> P4-SECTORS
  P4-MARK["P4-MARK · Oriented extension<br/>proposed"]
  P4-CHANNEL --> P4-MARK
  P4-SECTORS --> P4-MARK
  P4-ANYONS["P4-ANYONS · Comparison with anyons<br/>proposed"]
  P4-GRAPH --> P4-ANYONS
  P6-COLLAR --> P4-ANYONS
  P4-HEIGHT --> P4-ANYONS
  P4-MARK --> P4-ANYONS
  P4-SECTORS --> P4-ANYONS
  P4-CATEGORY --> P4-ANYONS
  P4-INDEX --> P4-ANYONS
```

## A1

**Proposed** · [Do Painlevé II poles count entanglement levels?](proofs/airy.md)

One-particle energies at a free Airy edge, finite real cut and threshold, with strict endpoint conventions.

[edge](glossary.md#edge) · [ER](glossary.md#er) · [PE](glossary.md#pe) · [TW](glossary.md#tw) · [BE](glossary.md#be)

## A2

**Diagnostic** · [Do the Airy and ODE pole locations agree numerically?](2026-12-29/edge-poles.csv)

Twelve crossings at three energies in a fixed window. Floating-point contour integration and quadrature.

[edge](glossary.md#edge)

## R1

**Proposed** · [Does the rectangular contraction give the moments of the three-arc operator?](proofs/replicas.md)

All finite-dimensional spin tensor products, normalized pure state, ordinary partial transpose and positive integer moment order.

[replica](glossary.md#replica) · [rectangle](glossary.md#rectangle) · [operator](glossary.md#operator)

## G1

**Proposed** · [Which surface does the rectangular experiment specify?](proofs/cover.md)

The abstract permutation cover of the marked sphere has rectangular modulus equivalent to $im$. No lattice limit.

[replica](glossary.md#replica) · [rectangle](glossary.md#rectangle) · [SV](glossary.md#sv)

## T0

**Open** · [Which microscopic twists converge with compatible local normalizations?](programme.md#the-square-torus-test)

Fixed positive arc fractions, each permutation word fixed before the limit. Control the relative error, anomaly, orientations and dependence on the chosen covering.

[circle](glossary.md#circle) · [replica](glossary.md#replica) · [JI](glossary.md#ji)

## S1

**Proposed** · [Given the moment hypothesis, do poles and residues recover the circle spectrum?](proofs/spectrum.md)

Conditional implication for positive trace-one operators. The moment hypothesis is an input. No claim that a particular family satisfies it.

[moments](glossary.md#moments) · [pole](glossary.md#pole) · [circle](glossary.md#circle)

## I1

**Diagnostic** · [How do four Ising ratios compare with their torus predictions?](2026-12-29/experiment.tex)

Two moments and two skew covers, equal and unequal cuts. Fits depend on the assumed convergence law.

[replica](glossary.md#replica) · [rectangle](glossary.md#rectangle) · [GI](glossary.md#gi)

## M1

**Open** · [Which marked operations could recover a distinguished inclusion?](neighbours.md#why-this-matters-here)

Formulate the additional data needed to identify an oriented inclusion and its categorical meaning, even given an unmarked theory.

[replica](glossary.md#replica)

## X1

**Open** · [Does the weighted Airy counting law extend to charged moments?](programme.md#a-test-beyond-free-particles)

Pure-wall XXZ crossover. The parity-weighted second moment is the first proposed discriminator. Particle counting alone cannot decide it.

[charge](glossary.md#charge) · [KR](glossary.md#kr) · [BC](glossary.md#bc)

## P2-S

**Proposed** · [Does one mixed real quadrature per torus recover the complete oriented circle spectrum?](proofs/phase-02/sparse.md)

Exact normalized samples at heights tending to infinity sublinearly in index, with nonzero twists tending subexponentially to zero. Recovers both vacuum shifts, signed joint multiplicities and the absolute trace in the specified frame.

[P2-trace](glossary.md#p2-trace) · [P2-sample](glossary.md#p2-sample) · [circle](glossary.md#circle) · [P2-FK](glossary.md#p2-fk)

## P6-ARC

**Proposed** · [Which full permutation tables come from a single pure state?](proofs/phase-06/arc.md)

Fixed finite block dimensions. Positive type, diagonal normalization, disjoint multiplication and three alternating averages are necessary and sufficient. No spatial locality or regulator limit.

[replica](glossary.md#replica) · [P6-DF](glossary.md#p6-df)

## P3-TRIPLE

**Proposed** · [Which oriented covers and multiplicities do three-arc words specify?](proofs/phase-03/triples.md)

All degrees, arbitrary cycle partitions, labelled or disconnected variants, reflection and deck weights. Linear independence of distinct classes at fixed degree for complex tensors when every arc dimension is at least that degree.

[replica](glossary.md#replica) · [P3-relative](glossary.md#p3-relative) · [SV](glossary.md#sv)

## P5-DIV

**Proposed** · [Which data turn a divisor into a normalized scalar and its connection ratios?](proofs/phase-05/divisor.md)

Units for sections in fixed frames. Polynomial exponential ambiguity under an entire growth bound, exact log-jet and ray criteria in any finite dimension, and marked scalar connection ratios when end models hold.

[P5-section](glossary.md#p5-section) · [P5-MALG](glossary.md#p5-malg) · [P5-FRED](glossary.md#p5-fred)

## P4-CLOSED

**Proposed** · [Which calibrated three-cut data extend to all smooth closed metrics?](proofs/phase-04/closed.md)

Oriented Belyi values at fixed words, Euler and smooth Weyl convention, consistency and Cauchy tests. Full reflection positivity remains separate.

[replica](glossary.md#replica) · [P3-relative](glossary.md#p3-relative) · [P4-frame](glossary.md#p4-frame) · [SV](glossary.md#sv) · [BR](glossary.md#br) · [P4-UNIF](glossary.md#p4-unif)

## P7-X

**Proposed** · [Which extra spectral data are equivalent to the full charged lift?](proofs/phase-07/sector-lift.md)

Trace-norm alignment modulo charge-preserving isometries. Counting even with one parity test is insufficient. Off-diagonal dephasing can preserve the full point process.

[charge](glossary.md#charge) · [P7-product](glossary.md#p7-product) · [P7-Ai](glossary.md#p7-ai) · [KR](glossary.md#kr) · [BC](glossary.md#bc)

## P1-LOCAL

**Proposed** · [Which single-copy and one-junction tests control a renormalized overlap?](proofs/phase-01/local.md)

Exact contraction, bounded weak operator convergence and additive error (3) for fixed words on spin tensor products. No continuum identification.

[replica](glossary.md#replica) · [P1-cycle](glossary.md#p1-cycle)

## P7-REM

**Proposed** · [Does the XXZ removal expansion control the off-diagonal spin density matrix?](proofs/phase-07/removal.md)

Thermodynamic tail in trace norm at fixed time, projected propagation and positive operator remainders for a Bernoulli reservoir. No assumption of Wick factorization.

[P7-wall](glossary.md#p7-wall) · [P7-KRV](glossary.md#p7-krv)

## P6-CONE

**Proposed** · [Do two sequences of Gaussian spectral sums certify spacelike vanishing?](proofs/phase-06/cone.md)

Finite complex frequency measures, including continuous spectra. Necessary and sufficient bounds at integer orders, an exact gap formula and a finite bandwidth error estimate.

[circle](glossary.md#circle) · [P6-CS](glossary.md#p6-cs)

## P2-J

**Proposed** · [How many high-order rectangles locally identify a smooth spectral family?](proofs/phase-02/jacobian.md)

The rank is controlled by mean differentials on equal-energy blocks. In full rank any sufficiently high distinct orders numbering the parameter dimension suffice locally, with a matching adaptive lower bound for smooth real scalar probes.

[P2-trace](glossary.md#p2-trace)

## P8-COUNT

**Proposed** · [Which pole counts and multiplicities are forced by a noisy spectral box?](proofs/phase-08/count.md)

Uniform enclosures for ordered weights above a floor. Explicit error budget from trace alone or an earlier heat bound, exact counts on successful contours and exact degeneracies with a gap prior.

[P8-box](glossary.md#p8-box) · [pole](glossary.md#pole) · [circle](glossary.md#circle) · [P5-FRED](glossary.md#p5-fred)

## P5-GL

**Proposed** · [Does one moving endpoint determine a two-variable Schrödinger kernel?](proofs/phase-05/triangular.md)

Complex symmetric, exponentially decaying trace-class kernels satisfying a specified second-order intertwining equation on a sufficiently far right tail. Linear triangular inversion with factorial remainder, full resolvent reconstruction and a transformed wave equation.

[P5-moving](glossary.md#p5-moving) · [P5-FRED](glossary.md#p5-fred) · [P5-CCR](glossary.md#p5-ccr)

## P4-HEAT

**Proposed** · [Do disconnected cylinder tests force a discrete spectrum with integer multiplicities?](proofs/phase-04/heat.md)

Exact finite continuous closed lengths and positive trace pairings with arbitrary permutations. No spectral ansatz or functor. The zero space is allowed.

[P4-cycles](glossary.md#p4-cycles) · [P4-SPEC](glossary.md#p4-spec)

## P4-ORBIT

**Proposed** · [Do positive closed contractions admit a simultaneous unitary tensor orbit?](proofs/phase-04/orbit.md)

Any set of finite-dimensional colours and finite-valence labels, including reflected variables and bare wires. Character construction, positivity on entry polynomials and compact orbit uniqueness.

[P4-diagrams](glossary.md#p4-diagrams) · [P4-SW](glossary.md#p4-sw) · [P4-SPEC](glossary.md#p4-spec)

## P5-POLAR

**Proposed** · [Which Laurent coefficients are forced by separated polar data?](proofs/phase-05/polar.md)

A convergent principal-part expansion with a bounded polynomial remainder, local coefficient sums and deterministic truncation and position errors under explicit geometric and growth estimates.

[P5-polarData](glossary.md#p5-polardata) · [P5-STEIN](glossary.md#p5-stein) · [P5-HZ](glossary.md#p5-hz)

## P6-FIVE

**Proposed** · [Do six separated product reductions force three independent entangled pairs?](proofs/phase-06/five.md)

Pure vector on five separable blocks with finite single-block entropies. After grouping the last three blocks, the state splits up to arc isometries. Includes a counterexample to the four-block shortcut.

[replica](glossary.md#replica) · [P6-JP](glossary.md#p6-jp) · [P6-HJPW](glossary.md#p6-hjpw)

## P5-SECTOR

**Proposed** · [How do normalized spectral sectors determine a rank-two connection?](proofs/phase-05/sectors.md)

Traceless rational systems with ordered semisimple leading term and polynomial exponent without a logarithm. Convergent Volterra construction, marked unipotent Stokes factors, parameter bounds and inverse uniqueness with local frame classes.

[P5-sectorData](glossary.md#p5-sectordata) · [P5-LW](glossary.md#p5-lw)

## P5-LEVELT

**Proposed** · [Which finite data specify the extension of a local regular singular frame?](proofs/phase-05/levelt.md)

Any complex rank. Residue exponents with actual shifts, right monodromy and invariant flags classify modulo holomorphic invertible left germs. Connection gauge and the rank-two scalar-monodromy exception are explicit.

[P5-regularData](glossary.md#p5-regulardata) · [P5-DM](glossary.md#p5-dm)

## P6-PATH

**Proposed** · [What spin marginal and boundary constraints represent a neutral fusion path?](proofs/phase-06/paths.md)

Arbitrary unitary fusion category, finite words, neutral vector. Arc density including endpoint weights, recoupling of spectators and the legal spin replica rule.

[P6-paths](glossary.md#p6-paths) · [replica](glossary.md#replica) · [P6-ANN](glossary.md#p6-ann) · [P6-L3](glossary.md#p6-l3)

## P4-ANNULUS

**Proposed** · [What is the exact Weyl factor for opposite mode deformations?](proofs/phase-04/annulus.md)

Four smooth spheres, one common logarithmic seam, independent small complex parameters and any fixed positive mode. Explicit uniformizing charts and a Dirichlet calculation including both infinity terms.

[P4-frame](glossary.md#p4-frame)

## P4-PROJECTION

**Proposed** · [Does one neutral projection in a known enlarged vacuum representation determine the inclusion?](proofs/phase-04/projection.md)

Expected subnets with common cyclic neutral subspace and local separation. Coherent projection measurements, an exact image test, unitary equivalence and norm sensitivity. The enlarged theory is input.

[P4-expected](glossary.md#p4-expected) · [P4-radial](glossary.md#p4-radial) · [P4-SPEC](glossary.md#p4-spec)

## P3-PEAK

**Proposed** · [Can one choose a meromorphic function with uniform local derivative tests?](proofs/phase-03/peaks.md)

Closed hyperbolic surfaces with injectivity radius and marked-point separation lower bounds. Explicit disc series and finite local tests give simultaneous value, derivative and simple critical point control in every genus.

[P3-RR](glossary.md#p3-rr) · [P4-UNIF](glossary.md#p4-unif) · [P3-MT](glossary.md#p3-mt)

## P6-SCALAR

**Proposed** · [Can countable scalar tests certify a whole commutant and operator identities?](proofs/phase-06/scalar.md)

Separable matrix indices with norm caps. Products, strong approximations, generated algebras and commutants reduce to finite polynomial tests along a common profile. No global decision bound.

[P6-cylinder](glossary.md#p6-cylinder)

## P4-BLIND

**Proposed** · [Can the neutral braided category or even an underlying object select a multiplication?](proofs/phase-04/blind.md)

Finite-group examples. Equal dimensions can give inequivalent module categories. With a fixed neutral arrow dictionary even the same graded object and coefficient magnitudes can conceal a product phase.

[P4-mixed](glossary.md#p4-mixed) · [P4-DMNO](glossary.md#p4-dmno) · [P4-DAV](glossary.md#p4-dav)

## P1-CLOCK

**Proposed** · [Can a local Hamiltonian concentrate its unique ground state on a spin computation?](proofs/phase-01/clock.md)

A fixed finite alphabet of one-site and nearest-neighbour projectors, with size- and position-dependent program. Unique frustration-free zero state, terminal error and exponentially many near-zero levels.

[P1-AGIK](glossary.md#p1-agik) · [P1-CLN](glossary.md#p1-cln)

## P4-NECK

**Proposed** · [Can the doubles of two near-tangent sewing families be controlled with sublinear inverse-gap cost?](proofs/phase-04/necks.md)

Two round holes in a round disc, or one round hole between flat cylinder ends. Explicit standard necks, compact cut remainders and an O(inverse square root of the gap) Weyl bound.

[P4-frame](glossary.md#p4-frame)

## P2-R

**Proposed** · [What do arbitrary unbounded subsets of the rectangular orders determine?](proofs/phase-02/rectangles.md)

Classifies all fixed-order subsequential power-sum data of positive trace-one matrices, including mass at zero. For thermal limits recovers total dimensions and degeneracies. A scalar turn or one additional nonredundant height fixes the vacuum energy.

[R1](#r1) · [operator](glossary.md#operator) · [P2-trace](glossary.md#p2-trace) · [circle](glossary.md#circle) · [P2-Hell](glossary.md#p2-hell)

## P8-RAW

**Proposed** · [What precision and how many preparations does normalization cost?](proofs/phase-08/raw.md)

Simultaneous estimates with explicit bias and denominator budgets. Matching adaptive cost bounds for a single real sign oracle with arbitrary size-dependent additive bias.

[R1](#r1) · [replica](glossary.md#replica) · [rectangle](glossary.md#rectangle) · [P8-readout](glossary.md#p8-readout) · [P8-EK](glossary.md#p8-ek) · [P8-KCG](glossary.md#p8-kcg)

## T1

**Open** · [Do all the thermal moment limits hold for a specified critical family?](2026-12-29/replicas.tex)

The proposed route needs only the rectangular cases of T0. The general lattice-to-continuum inference has no proof here.

[R1](#r1) · [G1](#g1) · [T0](#t0) · [moments](glossary.md#moments) · [circle](glossary.md#circle)

## H1

**Open** · [Do experiments over index-m sublattices give the normalized Hecke average?](programme.md#three-fixed-cuts-and-arbitrary-topology)

All unbranched lifts of the square base, including skew and repeated isomorphism classes. Physical realization remains conditional.

[G1](#g1) · [T0](#t0) · [circle](glossary.md#circle) · [HK](glossary.md#hk)

## B1

**Open** · [Can three fixed junctions supply consistently normalized partition functions at every genus?](programme.md#three-fixed-cuts-and-arbitrary-topology)

Use all transitive permutation triples, a common metric convention and continuity in each genus. Density does not imply stability.

[T0](#t0) · [replica](glossary.md#replica) · [SV](glossary.md#sv) · [BR](glossary.md#br)

## P2-C

**Proposed** · [Can the replica indices for exact oriented inversion be arbitrarily sparse, even prime?](proofs/phase-02/indices.md)

One explicitly chosen cyclic skew word per large allowed index, plus the four-copy reference. Requires the oriented ratio law and a scalar turn, or samples supplied in the specified basis.

[P2-S](#p2-s) · [P2-trace](glossary.md#p2-trace) · [P2-sample](glossary.md#p2-sample) · [rectangle](glossary.md#rectangle) · [replica](glossary.md#replica)

## P2-V

**Proposed** · [Do the joint counts give all Virasoro primaries and their null relations?](proofs/phase-02/virasoro.md)

An exact recursive necessary and sufficient test for the existence of a unitary graded representation of the two commuting Virasoro algebras. Gives its equivalence class at specified central charges. Local field structure needs additional input.

[P2-S](#p2-s) · [P2-trace](glossary.md#p2-trace) · [P2-modes](glossary.md#p2-modes) · [P2-Ast](glossary.md#p2-ast)

## P6-SEP

**Proposed** · [Which dimension-free permutation tables have a single Hilbert tensor vector?](proofs/phase-06/separable.md)

Positive type with diagonal normalization and disjoint multiplication. Vanishing binomial tails on any two one-arc cycle sequences are necessary and sufficient. Includes simultaneous finite-rank approximations.

[P6-ARC](#p6-arc) · [replica](glossary.md#replica) · [P6-OK](glossary.md#p6-ok) · [P6-NER](glossary.md#p6-ner)

## P3-TORUS

**Proposed** · [Which uniform genus-one words occur with each marked sublattice?](proofs/phase-03/torus.md)

All Euclidean triples, including the converse, marked periods, sublattice rotations, deck weights over both bases and unmarked source equivalence. No lattice limit.

[P3-TRIPLE](#p3-triple) · [P3-periods](glossary.md#p3-periods) · [P3-relative](glossary.md#p3-relative) · [rectangle](glossary.md#rectangle)

## P4-EULER

**Proposed** · [Can sphere experiments remove unknown complex cycle factors?](proofs/phase-04/euler.md)

Fixed connected words with known metric conversion and common nonzero cycle factors. Laurent calibration, zero-safe targets and an exact positive Euler ambiguity of the functor.

[P3-TRIPLE](#p3-triple) · [replica](glossary.md#replica) · [P4-frame](glossary.md#p4-frame)

## P3-LIFT

**Proposed** · [Which factorizations preserve local replica normalizations?](proofs/phase-03/lifts.md)

Arbitrary intermediate branching and fibre returns, marked weights, then fixed-word scalar sewing with compatible smooth metrics as a hypothesis. Joint leading data include zeros.

[P3-TRIPLE](#p3-triple) · [replica](glossary.md#replica) · [P3-relative](glossary.md#p3-relative) · [P1-cycle](glossary.md#p1-cycle) · [P4-frame](glossary.md#p4-frame)

## P1-FRAME

**Proposed** · [How do unit vacuum collars compare with a smooth closed metric?](proofs/phase-01/frame.md)

All fixed oriented covers, nonuniform branching and disconnected components. Conditional on closed smooth Weyl covariance, circle sewing and heat propagation. No singular metric law is assumed.

[P3-TRIPLE](#p3-triple) · [circle](glossary.md#circle) · [P3-relative](glossary.md#p3-relative) · [P4-frame](glossary.md#p4-frame) · [P1-exterior](glossary.md#p1-exterior) · [P4-UNIF](glossary.md#p4-unif) · [JI](glossary.md#ji) · [P1-BR2](glossary.md#p1-br2)

## P1-CAL

**Proposed** · [Do spin witnesses force complex local phases to cancel on every closed word?](proofs/phase-01/calibrate.md)

Positive two- and three-junction sphere contractions under a scalar factorization. Quantitative calibration by inverse pairs, including the restricted lengths 1, 2, 4 without length three.

[P3-TRIPLE](#p3-triple) · [replica](glossary.md#replica) · [P1-exterior](glossary.md#p1-exterior) · [P4-frame](glossary.md#p4-frame)

## P3-JOINT

**Proposed** · [Can different conjugates of one dessin approximate unrelated marked curves?](proofs/phase-03/joint.md)

For each genus and finite number of ordered points, simultaneous density at any finite list of embeddings distinct up to complex conjugation. The ordered passport agrees within a tuple. No degree bound for this simultaneous assertion.

[P3-TRIPLE](#p3-triple) · [P3-RR](glossary.md#p3-rr) · [P3-Bertini](glossary.md#p3-bertini) · [P3-DM](glossary.md#p3-dm) · [SV](glossary.md#sv)

## P3-LOW

**Proposed** · [How much degree do simultaneous pinches force on arbitrary dessins?](proofs/phase-03/lower.md)

Any degree and ramification. The number of sheets bounds the sum of disjoint essential annulus moduli up to the specified distortion. Includes punctured hyperbolic targets with ordered points required to be vertices.

[P3-TRIPLE](#p3-triple) · [P3-size](glossary.md#p3-size) · [P3-distance](glossary.md#p3-distance) · [P3-MCM](glossary.md#p3-mcm)

## P2-PL

**Proposed** · [Can a finite triangulation certify that a replica torus differs from its mirror?](proofs/phase-02/period-bounds.md)

Two integral-period trial cochains give exact enclosures by the determinant-one harmonic Gram constraint. A strict reduction certificate exists on some refinement for every non-self-conjugate torus.

[P3-TRIPLE](#p3-triple) · [replica](glossary.md#replica) · [P3-relative](glossary.md#p3-relative) · [P4-UNIF](glossary.md#p4-unif)

## P5-AENT

**Proposed** · [Does one complex cut divisor determine a weighted Airy determinant?](proofs/phase-05/airy-growth.md)

Any complex spectral measure with one finite exponential tilt. Entire order at most five in the cut and at most three for support bounded below. Normalization by the right tail, separately from the product in the coupling.

[P5-DIV](#p5-div) · [P5-weight](glossary.md#p5-weight) · [P5-AICON](glossary.md#p5-aicon) · [P5-FRED](glossary.md#p5-fred) · [edge](glossary.md#edge)

## P5-SPARSE

**Proposed** · [Can exponential tail information correct errors at infinitely many divisor sites?](proofs/phase-05/sparse.md)

Entire functions of finite order with a common normalization and stretched exponential log-derivative agreement. A sufficient radial density bound counts distinct mismatched sites independently of multiplicity.

[P5-DIV](#p5-div) · [P5-section](glossary.md#p5-section)

## P4-RP

**Proposed** · [Do countable standard-collar tests give positivity on arbitrary static cuts?](proofs/phase-04/positivity.md)

Smooth scalar Weyl law and continuous closed data. Arbitrarily many boundaries, common seam frames and finite families. Includes a sufficient microscopic Gram criterion.

[P4-CLOSED](#p4-closed) · [P4-frame](glossary.md#p4-frame) · [P4-positive](glossary.md#p4-positive) · [MW](glossary.md#mw)

## P1-RADIAL

**Proposed** · [Which microscopic layer tests select a single vacuum direction at an end?](proofs/phase-01/radial.md)

Noncommuting products at a fixed cycle length. Explicit direction, scalar and phase estimates under block contraction and a local terminal test. The vacuum energy growth law is an additional input.

[P1-LOCAL](#p1-local) · [circle](glossary.md#circle) · [P1-cycle](glossary.md#p1-cycle) · [P1-exterior](glossary.md#p1-exterior) · [P1-BR2](glossary.md#p1-br2)

## P7-TRUNC

**Proposed** · [Does a single total removal order control the entire state in trace norm?](proofs/phase-07/triangular.md)

Pair cancellation of diagonal lists controls the omitted charges. Exterior-power comparison and a quantitative bound for all blocks simultaneously.

[P7-REM](#p7-rem) · [P7-product](glossary.md#p7-product) · [P7-KRV](glossary.md#p7-krv) · [KR](glossary.md#kr)

## P7-FR

**Proposed** · [Which finite calculation and which pole divisors suffice for the mixed XXZ reservoir germ?](proofs/phase-07/freezing.md)

Derivation of the shifted transfer, permutation symmetries, rationality, pair isolation and decay in the static XXZ product at generic anisotropy, following Krajnik.

[P7-REM](#p7-rem) · [P7-wall](glossary.md#p7-wall) · [P7-KRF](glossary.md#p7-krf) · [P7-KRS](glossary.md#p7-krs)

## P6-NET

**Proposed** · [Do polarized cylinder coefficients admit a local positive-energy vacuum net?](proofs/phase-06/net.md)

Necessary and sufficient for generated cylinder nets with locally spanning grade projections, simple vacuum, discrete signed spectrum and finite heats. Constructs the mixed products, locality, local cyclicity and irreducibility. Conformal symmetry is separate.

[P6-CONE](#p6-cone) · [P2-trace](glossary.md#p2-trace) · [P6-cylinder](glossary.md#p6-cylinder)

## P8-WIND

**Proposed** · [Can a threshold be certified without floating point root isolation?](proofs/phase-08/wind.md)

Exact half-plane variant of the determinant test, rational Hermite forms, polynomial bit bound per cut and a standard-library checker.

[P8-COUNT](#p8-count) · [P8-box](glossary.md#p8-box) · [P8-HER](glossary.md#p8-her)

## P8-LOW

**Proposed** · [How many rectangular orders and digits does a fixed spectral floor require?](proofs/phase-08/lower.md)

Matching asymptotic replica order and noise threshold, including the first logarithmic correction, under a local count cap and a sorted tail envelope. Hard pairs agree at all low orders and are close at every higher order. Spectral oracle only.

[P8-COUNT](#p8-count) · [P8-box](glossary.md#p8-box) · [P8-AOSS](glossary.md#p8-aoss)

## P4-PROJECT

**Proposed** · [Do closed values give positive complete contractions at prescribed seam energies?](proofs/phase-04/projectors.md)

Arbitrary typed collared scalar data. Recover all projected matchings by finite positive-length filters or independent long-neck limits. Absolute tails retain the exposed collar lengths.

[P4-HEAT](#p4-heat) · [P4-collared](glossary.md#p4-collared) · [P4-cycles](glossary.md#p4-cycles)

## P8-ORBIT

**Proposed** · [How many noisy complete contractions suffice for simultaneous basis-independent tensor recovery?](proofs/phase-08/orbit.md)

Uniform separation by explicit finite degree and precision, including a rational search and bit bounds. The single unitary gauge applies to all vertices at once. No freeness or generic-rank hypothesis.

[P4-ORBIT](#p4-orbit) · [P4-diagrams](glossary.md#p4-diagrams) · [P4-SW](glossary.md#p4-sw) · [P8-orbitBall](glossary.md#p8-orbitball)

## P4-CHANNEL

**Proposed** · [Which finite charged measurements determine the represented algebra object?](proofs/phase-04/channels.md)

Specified finite neutral endomorphism category, irreducible inclusion, finite spanning field lists and oriented resolving arrows. Mixed complex products reconstruct the functor and multiplication, with a basis-free contraction option.

[P4-ORBIT](#p4-orbit) · [P4-localized](glossary.md#p4-localized) · [P4-mixed](glossary.md#p4-mixed) · [P4-PR8](glossary.md#p4-pr8)

## P5-PII

**Proposed** · [Do unlabelled pole locations recover Painlevé I and II with unknown parameter?](proofs/phase-05/painleve-i-ii.md)

Full complex pole sets, including rational and empty cases. Explicit meromorphic inverse, simultaneous sign gauge in II, pole coefficients, Hamiltonian-normalized scalars and marked connection ratios.

[P5-POLAR](#p5-polar) · [P5-DIV](#p5-div) · [P5-polarData](glossary.md#p5-polardata) · [P5-painleveData](glossary.md#p5-painlevedata) · [P5-STEIN](glossary.md#p5-stein) · [P5-HZ](glossary.md#p5-hz)

## P5-PIV

**Proposed** · [Which Painlevé IV solutions with unknown parameters share all their poles?](proofs/phase-05/painleve-iv.md)

For infinite pole sets, exact inverse up to a two-member Riccati fibre with identical normalized Hamiltonian scalar. Parameters and residue signs are recovered off that locus. Finite pole sets admit explicit rational enumeration.

[P5-POLAR](#p5-polar) · [P5-DIV](#p5-div) · [P5-polarData](glossary.md#p5-polardata) · [P5-painleveData](glossary.md#p5-painlevedata) · [P5-STEIN](glossary.md#p5-stein)

## P6-GAP

**Proposed** · [Can uniformly gapped spin vacua realize a nontrivial thermal table?](proofs/phase-06/gap.md)

Bounded finite-range spin rings with unique ground line and uniform gap, or the five-block entropy and clustering hypotheses. Every raw limit splits into three pair tables. The fixed rectangular ratios tend to one.

[P6-FIVE](#p6-five) · [R1](#r1) · [replica](glossary.md#replica) · [rectangle](glossary.md#rectangle) · [operator](glossary.md#operator) · [moments](glossary.md#moments) · [P6-HAST](glossary.md#p6-hast) · [P6-NS](glossary.md#p6-ns)

## P5-SCH

**Proposed** · [Which scalar jets and marked data does a Schlesinger germ supply?](proofs/phase-05/schlesinger.md)

Arbitrary complex rank on the trivial bundle. Monodromy with actual exponents and resonant flags, linear splitting criterion, independent moving positions and exact mixed log derivatives.

[P5-LEVELT](#p5-levelt) · [P5-schlesinger](glossary.md#p5-schlesinger) · [P5-regularData](glossary.md#p5-regulardata) · [P5-DM](glossary.md#p5-dm) · [P5-KS](glossary.md#p5-ks)

## P6-SPIN

**Proposed** · [Can unconstrained spins implement a regular fusion path ring with a fixed local penalty?](proofs/phase-06/spin.md)

Every unitary fusion category, generating site with vacancy and fixed endpoint-preserving Hermitian interaction. Exact legal sector, gap per mismatch, heat comparison and interval compression at the same size.

[P6-PATH](#p6-path) · [P6-paths](glossary.md#p6-paths) · [P6-PR44](glossary.md#p6-pr44)

## P4-HEIGHT

**Proposed** · [Can a finite unit-sector projection identify the height-net inclusion in a common scaling limit?](proofs/phase-04/height-mark.md)

Coherent path projection, total preparations with mixed Gram limits, an idempotence test and the Haag-dual compression argument. Requires a common comparison on the enlarged theory.

[P6-PATH](#p6-path) · [P4-PROJECTION](#p4-projection) · [P4-expected](glossary.md#p4-expected) · [P6-PR1](glossary.md#p6-pr1) · [P4-PR8](glossary.md#p4-pr8)

## P6-CHIRAL

**Proposed** · [Do the scalar tests construct a separable chiral conformal vacuum net?](proofs/phase-06/chiral.md)

Necessary and sufficient branch test with integer rotations, local diffeomorphism covariance, split and optional strong additivity. Neither a sector-completeness criterion by itself nor an identification of a full modular trace.

[P6-SCALAR](#p6-scalar) · [P6-chiraldata](glossary.md#p6-chiraldata) · [P6-MTW](glossary.md#p6-mtw)

## P1-PROGRAM

**Proposed** · [Can a finite instruction set prepare sparse spins and adjust all raw cycle powers independently of their lift ratios?](proofs/phase-01/program.md)

Sublogarithmically many payload qubits and subpolynomial inverse accuracy. A separate pair track gives a prescribed multiple of the conformal cycle law at every fixed order and macroscopic cut.

[P1-CLOCK](#p1-clock) · [replica](glossary.md#replica) · [P1-exterior](glossary.md#p1-exterior)

## P2-A

**Proposed** · [Which rational angles distinguish signed integer spins and with what separation?](proofs/phase-02/angles.md)

Exact cyclotomic divisibility criterion with fixed or arbitrary total multiplicity. One mixed real readout at an odd prime angle can resolve a bounded spin block. Includes precision bounds and trace-class collisions.

[P2-R](#p2-r) · [P2-trace](glossary.md#p2-trace) · [P2-sample](glossary.md#p2-sample)

## P2-M

**Proposed** · [How does uniqueness change if a spectral sum is relaxed to a moment transform or bounded interpolation?](proofs/phase-02/continuation.md)

Sharp reciprocal-sum criterion for general probability measures and bounded holomorphic functions, compared with unbounded-order uniqueness of discrete spectra. Separates analytic continuation of the limit, entropy and nonintegral-order convergence.

[P2-R](#p2-r) · [P2-trace](glossary.md#p2-trace) · [P2-Muntz](glossary.md#p2-muntz) · [operator](glossary.md#operator)

## S2

**Open** · [Can spectra be extracted from finite, noisy measurements?](programme.md#the-programme-beyond-the-examples)

Pass from exact limits to certified resolution at fixed dimension cutoff with spectral separation, tail and measurement error assumptions.

[T1](#t1) · [S1](#s1) · [pole](glossary.md#pole)

## U1

**Open** · [Do the three-region vacuum experiments determine the continuum theory?](programme.md#three-fixed-cuts-and-arbitrary-topology)

Reconstruction up to equivalence in the specified bosonic class. Establish the axioms for the recovered family of amplitudes.

[B1](#b1) · [circle](glossary.md#circle) · [MW](glossary.md#mw)

## P2-F

**Proposed** · [Can any fixed finite replica budget distinguish all compact free-boson spectra?](proofs/phase-02/finite.md)

For D compact bosons the generic local smooth real query count is D squared. Fewer smooth answers fail even adaptively. Across unbounded D, a fixed finite set of calibrated closed-surface data fails. No assumption about finite-size corrections.

[P2-J](#p2-j) · [P2-C](#p2-c) · [P2-trace](glossary.md#p2-trace) · [P2-sample](glossary.md#p2-sample) · [P2-Nar](glossary.md#p2-nar) · [replica](glossary.md#replica)

## P2-N

**Proposed** · [Do separated dimensions make primary multiplicities robust?](proofs/phase-02/null-walls.md)

Finite sufficient certificate with rank and assignment tests. A unitary Virasoro-pair example at charge one has a uniform spectral gap but a discontinuous primary count. No modular realization of the example asserted.

[P2-V](#p2-v) · [P2-trace](glossary.md#p2-trace) · [P2-modes](glossary.md#p2-modes) · [P2-Gra](glossary.md#p2-gra)

## P3-TNET

**Proposed** · [How many square-lift copies suffice near a torus cusp?](proofs/phase-03/torus-cost.md)

Explicit rounding and matching worst order of the minimum index in every height band from Y to 2Y with Y at least one, in marked or unmarked conformal distance. Lower bound restricted to the square family.

[P3-TORUS](#p3-torus) · [P3-periods](glossary.md#p3-periods) · [P3-distance](glossary.md#p3-distance)

## P3-NET

**Proposed** · [How many replicas approximate an arbitrary marked compact curve?](proofs/phase-03/net.md)

Every genus, ordered points and germs. A simple degree g+1 pencil with radius certificate gives inverse-square accuracy cost, smooth metric control and a single passport with cycle lengths 1, 2 and 4 for each common mesh.

[P3-TRIPLE](#p3-triple) · [P3-TORUS](#p3-torus) · [P3-distance](glossary.md#p3-distance) · [P3-RR](glossary.md#p3-rr) · [P3-LAT](glossary.md#p3-lat) · [SV](glossary.md#sv) · [BR](glossary.md#br)

## P2-D

**Proposed** · [Can complex determinant zeros recover both the absolute scale and signed spin classes?](proofs/phase-02/determinants.md)

At one denominator d greater than one, exact power sums with twist k/d and height k give the absolute scale and spin classes modulo d. Also classifies the positive determinant limit when mass escapes.

[P2-R](#p2-r) · [P3-TORUS](#p3-torus) · [pole](glossary.md#pole) · [P2-trace](glossary.md#p2-trace) · [P2-sample](glossary.md#p2-sample) · [P5-FRED](glossary.md#p5-fred) · [P3-periods](glossary.md#p3-periods)

## P2-K

**Proposed** · [Do all thermal moments, all macroscopic cuts and a raw power law force the rotated square?](proofs/phase-02/qubits.md)

Translation-invariant pure qubits match arbitrary thermal power sums at every fixed order with errors smaller than any inverse power, but fail the eight-copy square prediction. One state per size for all macroscopic arcs.

[R1](#r1) · [P3-TORUS](#p3-torus) · [replica](glossary.md#replica) · [rectangle](glossary.md#rectangle) · [operator](glossary.md#operator) · [circle](glossary.md#circle) · [moments](glossary.md#moments)

## P2-T

**Proposed** · [Does every skew square lift admit a positive row transfer before taking any limit?](proofs/phase-02/rows.md)

All normalized pure finite spin states, every marked square lift. A positive row commutes with the cyclic shift, giving exact Fourier-sector power sums, a signed closure and a universal absolute bound on the normalized scalar.

[R1](#r1) · [P3-TORUS](#p3-torus) · [replica](glossary.md#replica) · [P3-periods](glossary.md#p3-periods) · [P2-row](glossary.md#p2-row) · [operator](glossary.md#operator)

## P2-E

**Proposed** · [Which cylinder origins and chiral charges survive unknown energy, momentum and index factors?](proofs/phase-02/frames.md)

Absolute discrete shifted spectra on a marked sparse path. Exact nuisance translations and their removal by a scalar turn. Separates integral-spin modular phases from lifted chiral charge recovery.

[P2-S](#p2-s) · [P3-TORUS](#p3-torus) · [P2-trace](glossary.md#p2-trace) · [P2-CL](glossary.md#p2-cl) · [P3-periods](glossary.md#p3-periods)

## P3-HECKE

**Proposed** · [What is the full Hecke law with replica denominators?](proofs/phase-03/hecke.md)

All positive indices and weight-zero scalar functions, exact flags, cyclic inversion and repeated sublattices. Fixed-word sewing gives the normalized H1 implication, square calibration, homothety predictions and spin filters.

[P3-TORUS](#p3-torus) · [P3-LIFT](#p3-lift) · [P3-periods](glossary.md#p3-periods) · [P4-frame](glossary.md#p4-frame) · [P2-trace](glossary.md#p2-trace) · [circle](glossary.md#circle) · [HK](glossary.md#hk)

## P1-HOLES

**Proposed** · [How do finite collars and extra regular holes affect vacuum amplitudes?](proofs/phase-01/holes.md)

Independent Hilbert boundary states with nonzero vacuum projection, fixed or quantified moving data. Normalized error (1) retains functional norms, gap, degree and all cycle lengths.

[P1-FRAME](#p1-frame) · [circle](glossary.md#circle) · [P1-exterior](glossary.md#p1-exterior) · [P1-BR2](glossary.md#p1-br2)

## P3-BOUNDED

**Proposed** · [Can all conformal collars be thickened at additive area cost?](proofs/phase-03/bounded.md)

Explicit flat cylinder and smooth cusp modifications give uniform local conformal charts and separated marks on the same compact curve. Area is bounded by a universal multiple of the topological and reciprocal-length cost.

[P3-LOW](#p3-low) · [P3-size](glossary.md#p3-size)

## P5-TILT

**Proposed** · [Which traces or coupling divisors recover the continuous Airy spectral measure?](proofs/phase-05/airy-transform.md)

One exponential tilt, exact Fourier reconstruction, complex and positive range tests, and a finite-frequency bound from whole-line weighted error. Coupling divisors suffice on an accumulating set of cuts.

[P5-AENT](#p5-aent) · [P5-weight](glossary.md#p5-weight) · [P5-FRED](glossary.md#p5-fred)

## P7-SAD

**Proposed** · [Can the XXZ double saddle be controlled in trace norm at growing order?](proofs/phase-07/saddle.md)

From the static mixed determinant, uniform on compact crossover and cut sets, all fillings. Bounds through logarithmic order with factorial denominators, and one-body convergence with error of order $\ell^{-1/2}$.

[P7-REM](#p7-rem) · [P5-AENT](#p5-aent) · [P7-wall](glossary.md#p7-wall) · [P7-front](glossary.md#p7-front) · [P5-weight](glossary.md#p5-weight) · [P7-KRS](glossary.md#p7-krs) · [KR](glossary.md#kr)

## P5-POS

**Proposed** · [Which complex Airy spectral measures give positive contractions at every cut?](proofs/phase-05/airy-positive.md)

Full-line bounded realization exactly for bounded densities. Positivity and contractivity characterize densities in the unit interval. The two-variable kernel identifies the measure even for unknown or different admissible tilts.

[P5-AENT](#p5-aent) · [P5-weight](glossary.md#p5-weight)

## P7-KDV

**Proposed** · [Do signed and decreasing Airy weights give normalized nonlinear waves with composable spectral insertions?](proofs/phase-07/kdv.md)

Lower-bounded complex spectral measures of finite exponentially tilted variation. KdV and both linear wave equations by rank-one dressing, commutation, coincident marks, quadrature and meromorphic continuation.

[P5-AENT](#p5-aent) · [P7-wave](glossary.md#p7-wave) · [P5-weight](glossary.md#p5-weight) · [P5-CCR](glossary.md#p5-ccr)

## P7-JUMP

**Proposed** · [Does a bounded variation Airy weight admit a quantitative rank-two limit of endpoint connections?](proofs/phase-07/jump.md)

Complex profiles on the positive half-line. Explicit spectral Stieltjes derivative, cut equation, determinant recovery and locally uniform weighted error for step approximations.

[P5-AENT](#p5-aent) · [P7-jumpData](glossary.md#p7-jumpdata) · [P5-weight](glossary.md#p5-weight) · [P5-CCR](glossary.md#p5-ccr)

## P5-HANKEL

**Proposed** · [Does a single cut divisor recover a general scalar additive Hankel profile?](proofs/phase-05/hankel.md)

Entire profiles with controlled translation growth and right decay. Exact inverse up to a global sign, square zero orders and triangular factor orders, a range test and a contraction estimate on a signed right tail.

[P5-DIV](#p5-div) · [P5-SPARSE](#p5-sparse) · [P5-hankelData](glossary.md#p5-hankeldata) · [P5-FRED](glossary.md#p5-fred) · [P5-BOTH](glossary.md#p5-both)

## P4-MW

**Proposed** · [Which preprint hypotheses and conclusions match three-cut data?](proofs/phase-04/mcnamara-wang.md)

Conditional on McNamara–Wang v1, calibrated values and the full reflection test. Oriented Riemannian source with static cut germs. Gives functorial equivalence and invariant spans, with separate local and marking questions.

[P4-CLOSED](#p4-closed) · [P4-RP](#p4-rp) · [MW](glossary.md#mw) · [P4-frame](glossary.md#p4-frame) · [P4-positive](glossary.md#p4-positive)

## P7-STAT

**Proposed** · [Do the two static fusion residues determine the full mixed XXZ determinant?](proofs/phase-07/static.md)

Derivation of Krajnik (4.40) from the folded spin vertex for every finite order and all Bernoulli fillings. Transposition, twist and both residue normalizations are retained.

[P7-REM](#p7-rem) · [P7-FR](#p7-fr) · [P7-wall](glossary.md#p7-wall) · [P7-KRF](glossary.md#p7-krf) · [P7-KRS](glossary.md#p7-krs)

## P6-EXT

**Proposed** · [Do incomplete scalar observations have a common local realization?](proofs/phase-06/completion.md)

Countable polynomial and positive-collar observations at a fixed signed spectrum. A finite polynomial hierarchy is exact with grade preparation bounds. Without bounds use an infinite branch, with no claimed decision rate.

[P6-NET](#p6-net) · [P6-CONE](#p6-cone) · [P6-cylinder](glossary.md#p6-cylinder) · [P2-trace](glossary.md#p2-trace)

## P8-COST

**Proposed** · [Can one match preparation, site and raw precision bounds with actual finite spin states?](proofs/phase-08/cost.md)

Power-law uniform bias and divisor hypotheses, rectangular signs or adversarial raw precision. Matching logarithmic asymptotics for a scalar class and, under a stated sufficient exponent condition, pure qubit states on equal arcs. No common Hamiltonian.

[P8-LOW](#p8-low) · [P8-RAW](#p8-raw) · [R1](#r1) · [P8-readout](glossary.md#p8-readout) · [P8-box](glossary.md#p8-box) · [operator](glossary.md#operator) · [rectangle](glossary.md#rectangle)

## P4-SEW

**Proposed** · [Do collared scalar data admit a unique nondegenerate unitary sewing representation?](proofs/phase-04/sewing.md)

Independent construction for any set of bosonic boundary types, all ordered gluings and adjoints, finite positive heat loops or zero spaces, and arbitrary positive collars. No local net output at this step.

[P4-HEAT](#p4-heat) · [P4-PROJECT](#p4-project) · [P4-ORBIT](#p4-orbit) · [P4-collared](glossary.md#p4-collared) · [P4-representation](glossary.md#p4-representation)

## P8-DEG

**Proposed** · [Can one compute the least separating degree and sharp noise exponent of a finite tensor signature?](proofs/phase-08/degree.md)

Terminating real-algebraic decision and recovery algorithms. Optimal deterministic precision and adaptive direct-sign query and streaming costs up to constants at fixed signature. Directed cycles attain arbitrarily high exponents.

[P8-ORBIT](#p8-orbit) · [P8-WIND](#p8-wind) · [P8-RAW](#p8-raw) · [P4-diagrams](glossary.md#p4-diagrams) · [P8-orbitBall](glossary.md#p8-orbitball)

## P4-CATEGORY

**Proposed** · [Which additional field identification recovers the original fusion category in order?](proofs/phase-04/category.md)

Finite semisimple case. A measured connected commutative separable algebra determines its oriented module category. A product-preserving identification with a dominant central functor identifies the intended target.

[P4-CHANNEL](#p4-channel) · [P4-mixed](glossary.md#p4-mixed) · [P4-DMNO](glossary.md#p4-dmno) · [P4-PR8](glossary.md#p4-pr8)

## P5-FN

**Proposed** · [Do Painlevé II pole sites and marked spectral data determine each other?](proofs/phase-05/flaschka-newell.md)

Meromorphic solutions for arbitrary parameter at a regular base time. Six Stokes matrices, parameter, and a regular singular filtration modulo simultaneous sign. The Riccati family at one half shows why a line can be indispensable.

[P5-PII](#p5-pii) · [P5-SECTOR](#p5-sector) · [P5-LEVELT](#p5-levelt) · [P5-painleveData](glossary.md#p5-painlevedata) · [P5-sectorData](glossary.md#p5-sectordata) · [P5-regularData](glossary.md#p5-regulardata) · [P5-LW](glossary.md#p5-lw)

## P5-CUBIC

**Proposed** · [How do all other Painlevé I poles fix one cubic oscillator and its spectral frame?](proofs/phase-05/cubic.md)

Sixth inverse-power sum and explicit ramified normalization for the classical cubic oscillator correspondence. Equality of marked jumps gives the exact graph over the full deformation pole set.

[P5-PII](#p5-pii) · [P5-POLAR](#p5-polar) · [P5-SECTOR](#p5-sector) · [P5-polarData](glossary.md#p5-polardata) · [P5-painleveData](glossary.md#p5-painlevedata) · [P5-sectorData](glossary.md#p5-sectordata) · [P5-MAS](glossary.md#p5-mas) · [P5-HZ](glossary.md#p5-hz) · [P5-SHIM](glossary.md#p5-shim)

## P5-SHARE

**Proposed** · [How many pole sites must two distinct Painlevé divisors disagree on?](proofs/phase-05/pole-overlap.md)

Integrated count inequalities from contact orders in I, II and IV with possibly different parameters. For an infinite union, a vanishing fraction of exact site errors is removable in the uniqueness sense.

[P5-PII](#p5-pii) · [P5-PIV](#p5-piv) · [P5-DIV](#p5-div) · [P5-polarData](glossary.md#p5-polardata) · [P5-STEIN](glossary.md#p5-stein)

## P5-LOC

**Proposed** · [Can one test an entire candidate Painlevé divisor using Laurent sums at its sites alone?](proofs/phase-05/local-tests.md)

Necessary and sufficient finite jet tests at every site of an infinite separated set for I, II and IV. In II no sign list, parameter or prior square-root test is required. Each coefficient still uses a full convergent sum.

[P5-POLAR](#p5-polar) · [P5-PII](#p5-pii) · [P5-PIV](#p5-piv) · [P5-polarData](glossary.md#p5-polardata) · [P5-painleveData](glossary.md#p5-painlevedata)

## P6-CUT

**Proposed** · [Does a limiting three-pair state retain the fusion associator?](proofs/phase-06/cut.md)

Neutral regular paths of any fixed unitary fusion category. A norm pair limit or the five-block conditions yield natural unitary spectator actions and their joint-support identity (25), also for countable Schmidt rank.

[P6-PATH](#p6-path) · [P6-FIVE](#p6-five) · [P6-GAP](#p6-gap) · [P6-paths](glossary.md#p6-paths)

## P5-FUCH

**Proposed** · [Which scalar equations are equivalent to traceless rank-two Schlesinger germs?](proofs/phase-05/rank-two.md)

A fourth-order system with algebraic tests at one point, constructive recovery from mixed jets given exponents, exact triangular loss on reducible tuples and algebraic fibres for unknown diagonal traces.

[P5-SCH](#p5-sch) · [P5-schlesinger](glossary.md#p5-schlesinger) · [P5-regularData](glossary.md#p5-regulardata) · [P5-KS](glossary.md#p5-ks)

## P6-INDEX

**Proposed** · [Can finite scalar tasks test a two-interval index ceiling and bound unseen sectors?](proofs/phase-06/index.md)

Strongly additive chiral conformal case. A conjugate for one two-interval inclusion with a prescribed norm bound is equivalent to complete rationality with that index ceiling.

[P6-CHIRAL](#p6-chiral) · [P6-SCALAR](#p6-scalar) · [P6-chiraldata](glossary.md#p6-chiraldata) · [P6-BKLR](glossary.md#p6-bklr) · [P4-KLM](glossary.md#p4-klm)

## P2-Q

**Proposed** · [Can low signed multiplicities be certified without an absolute calibration?](proofs/phase-02/precision.md)

Two torus words per height and a finite list of separated total levels with enclosures. Explicit additive error, thermal tail, angular separation and copy bounds. No growing-order lattice estimate.

[P2-A](#p2-a) · [P2-R](#p2-r) · [P3-TORUS](#p3-torus) · [P2-trace](glossary.md#p2-trace) · [P2-sample](glossary.md#p2-sample) · [P3-periods](glossary.md#p3-periods)

## P2-O

**Proposed** · [Do independently forgotten orientations, real parts or magnitudes have the same ambiguity?](proofs/phase-02/orientation.md)

Exact sparse-sample invariants are global reflection, folded counts at zero momentum shift, and reflected convolution respectively. Compact-boson products show strict loss even with all rectangular data.

[P2-S](#p2-s) · [P2-F](#p2-f) · [P2-trace](glossary.md#p2-trace) · [P2-sample](glossary.md#p2-sample) · [P2-Nar](glossary.md#p2-nar) · [replica](glossary.md#replica)

## P2-Y

**Proposed** · [How many labelled symmetry insertions recover internal multiplicities?](proofs/phase-02/symmetry.md)

A specified compact unitary group action on joint weight spaces. Character restrictions give the exact ambiguity. For finite groups one generator per conjugacy class of cyclic subgroups is universally necessary and sufficient.

[P2-S](#p2-s) · [P2-A](#p2-a) · [P2-V](#p2-v) · [P2-F](#p2-f) · [P2-trace](glossary.md#p2-trace) · [P2-modes](glossary.md#p2-modes) · [P2-BOS](glossary.md#p2-bos)

## P2-STABLE

**Proposed** · [Does one mixed quadrature per sparse order admit a computable finite accuracy guarantee?](proofs/phase-02/stability.md)

Explicit terminating search on a compact enlargement at bounded square scale. One nonzero sample supplies a scale bound. Gives spin-resolved repeated entries without separation, with a one-boson obstruction to global uniformity.

[P2-S](#p2-s) · [P2-F](#p2-f) · [P2-trace](glossary.md#p2-trace) · [P2-distance](glossary.md#p2-distance)

## P3-COLLAR

**Proposed** · [Can every matched double use compatible replica seams?](proofs/phase-03/collar.md)

Simultaneous smooth approximation of any finite library with fixed smaller standard collars, all parameter matchings, reflections and self-gluings. Common seam graph of any prescribed positive winding and cycles of length 1, 2, 4. Geometry only.

[P3-TRIPLE](#p3-triple) · [P3-TORUS](#p3-torus) · [P3-NET](#p3-net) · [P4-positive](glossary.md#p4-positive) · [P4-collared](glossary.md#p4-collared) · [P3-Runge](glossary.md#p3-runge) · [P3-RR](glossary.md#p3-rr)

## P3-SPHERE

**Proposed** · [Can one connected sphere cancel every cycle factor of an approximation passport?](proofs/phase-03/sphere.md)

A planar patch replacement gives a sphere of the forced degree n+g for every common mesh in range. One ratio or three fixed low-degree spheres suffice under the local factor model with known metric conversion.

[P3-NET](#p3-net) · [P3-TRIPLE](#p3-triple) · [P4-EULER](#p4-euler) · [replica](glossary.md#replica) · [P4-frame](glossary.md#p4-frame)

## P1-REFINE

**Proposed** · [Can microscopic tests on one patch imply subdivision invariance for all fixed words?](proofs/phase-01/refine.md)

Positive cycle scales with a numerical Weyl convention. A nine-face open tensor, its norm and local mixed end comparisons suffice for every fixed iterate of odd square subdivision. No continuum Hilbert theory assumed.

[P1-LOCAL](#p1-local) · [P3-TRIPLE](#p3-triple) · [P3-TORUS](#p3-torus) · [P3-NET](#p3-net) · [replica](glossary.md#replica) · [P1-cycle](glossary.md#p1-cycle) · [P4-frame](glossary.md#p4-frame) · [P3-relative](glossary.md#p3-relative)

## P3-THICK

**Proposed** · [Can one bound copies from genus, injectivity radius, mark separation and tolerance?](proofs/phase-03/intrinsic.md)

All compact oriented genera. Explicit uniform bounds with linear genus growth and inverse squares of the short scale and tanh of the distance tolerance, a common bounded-length passport in higher genus, and all geodesic length ratios controlled.

[P3-PEAK](#p3-peak) · [P3-NET](#p3-net) · [P3-TORUS](#p3-torus) · [P4-frame](glossary.md#p4-frame) · [P4-UNIF](glossary.md#p4-unif) · [P3-distance](glossary.md#p3-distance)

## P2-H

**Proposed** · [Does uniqueness of the finite-volume vacuum rescue the rectangular inference?](proofs/phase-02/parents.md)

Size-dependent, translation-invariant frustration-free qubit Hamiltonians with squared-logarithmic range have a unique ground state obeying the rectangular counterexample and an exponentially small gap. A logarithmic range suffices at fixed power accuracy.

[P2-K](#p2-k) · [replica](glossary.md#replica) · [P2-JC](glossary.md#p2-jc) · [P2-PG](glossary.md#p2-pg)

## P2-P

**Proposed** · [Do equal-shape tests on square lifts alone force discrete energies and consistent rational rotations?](proofs/phase-02/tower.md)

From pure spin data with sparse height limits, a positive scale and integer-dilation consistency, obtain one integer-multiplicity heat spectrum, compatible residues and sectorwise summable convergence. No angular continuity or higher-genus assumptions.

[P2-T](#p2-t) · [P2-R](#p2-r) · [P2-row](glossary.md#p2-row) · [P2-width](glossary.md#p2-width) · [replica](glossary.md#replica)

## P3-TRANSFER

**Proposed** · [What is the transfer law for higher-genus replica words?](proofs/phase-03/transfer.md)

Connected flag weights, Euler-normalized finite permutation sums, exponential and wreath identities, conditional replica implementation and a scalar noncommutation witness for every genus at least two.

[P3-LIFT](#p3-lift) · [P3-NET](#p3-net) · [P3-HECKE](#p3-hecke) · [P3-sums](glossary.md#p3-sums) · [P4-frame](glossary.md#p4-frame) · [P3-BNT](glossary.md#p3-bnt) · [P3-ORB](glossary.md#p3-orb)

## P1-SEW

**Proposed** · [Do single-copy and one-end microscopic tests imply the twist amplitudes on arbitrary covers?](proofs/phase-01/sewing.md)

Conditional T0 for every fixed oriented word including mixed branching. Ordinary interval and circle sewing, quantitative vector and cycle comparisons, regular holes and normalized errors (1). No specified Hamiltonian is assumed to pass.

[P1-LOCAL](#p1-local) · [P1-RADIAL](#p1-radial) · [P1-FRAME](#p1-frame) · [P1-HOLES](#p1-holes) · [P3-TRIPLE](#p3-triple) · [replica](glossary.md#replica) · [P3-relative](glossary.md#p3-relative) · [P1-cycle](glossary.md#p1-cycle) · [P1-exterior](glossary.md#p1-exterior) · [P4-frame](glossary.md#p4-frame) · [P1-BR2](glossary.md#p1-br2)

## P1-BLOCK

**Proposed** · [Can a punctured hemisphere be compressed into finite spin blocks?](proofs/phase-01/compression.md)

Ordinary open and closed boundary sewing and local compact-family norm estimates. Fixed finite grid, vanishing physical radius. Superpolynomial vector accuracy at polylogarithmic qubit cost per interval.

[P1-FRAME](#p1-frame) · [P1-HOLES](#p1-holes) · [circle](glossary.md#circle) · [P1-exterior](glossary.md#p1-exterior) · [P1-BR2](glossary.md#p1-br2)

## P3-CORRECT

**Proposed** · [Can one correct local holomorphic peaks without losing a global area factor?](proofs/phase-03/correction.md)

An explicit sup-norm right inverse on line-bundle-valued (0,1)-forms on the uniformly charted surface. No bound on a numerical elliptic solver.

[P3-BOUNDED](#p3-bounded) · [P3-Elliptic](glossary.md#p3-elliptic) · [P3-size](glossary.md#p3-size)

## P7-EDGE

**Proposed** · [Does the physical weak-interaction XXZ front admit the full charged lift under the mixed static identity?](proofs/phase-07/edge.md)

From Krajnik (4.40), spin tail convergence after carrier rotation and cell embedding. Closed-disc charged error $O(\ell^{-1})$ for all integer orders simultaneously at filling bounded below, including the pure wall. No finite-time Gaussian assumption.

[P7-X](#p7-x) · [P7-REM](#p7-rem) · [P7-TRUNC](#p7-trunc) · [P7-SAD](#p7-sad) · [P7-wall](glossary.md#p7-wall) · [P7-front](glossary.md#p7-front) · [P7-product](glossary.md#p7-product) · [P7-KRS](glossary.md#p7-krs) · [charge](glossary.md#charge)

## P5-AIRY

**Proposed** · [Does one coupling’s cut divisor determine the entire weighted Airy problem?](proofs/phase-05/airy-inverse.md)

One known nonzero coupling determines any complex spectral measure with one finite exponential tilt. Includes exact value sets, sparse divisor uncertainty, a sharp error-count power for lower bounded support and real-divisor counterexamples. No interacting charged lift.

[P5-AENT](#p5-aent) · [P5-GL](#p5-gl) · [P5-TILT](#p5-tilt) · [P5-POS](#p5-pos) · [P5-SPARSE](#p5-sparse) · [P5-weight](glossary.md#p5-weight) · [KR](glossary.md#kr) · [charge](glossary.md#charge)

## P7-RANK

**Proposed** · [Which weighted Airy kernels have a finite Cauchy numerator after a rational change of variable?](proofs/phase-07/rank.md)

For any one-tilt complex measure the exact class is finite steps plus atoms. Each active step costs twice the rational degree and each isolated pure atom costs two. Direct obstruction for the XXZ weight and a separate test on the dual kernel.

[P5-AENT](#p5-aent) · [P5-POS](#p5-pos) · [P7-JUMP](#p7-jump) · [P5-weight](glossary.md#p5-weight) · [P7-front](glossary.md#p7-front) · [P7-Ai](glossary.md#p7-ai)

## P5-RH

**Proposed** · [Does a single Hankel cut divisor determine a function of a continuous spectral parameter?](proofs/phase-05/two-lines.md)

Rapid two-line data with exponential moment growth. Exact equivalence modulo sign, right normalization, solvability locus, both scalar log derivatives and the time equation in rank two.

[P5-HANKEL](#p5-hankel) · [P5-twoLines](glossary.md#p5-twolines) · [P5-hankelData](glossary.md#p5-hankeldata) · [P5-FRED](glossary.md#p5-fred) · [P5-BOTH](glossary.md#p5-both) · [P5-CCG](glossary.md#p5-ccg)

## P5-CROSS

**Proposed** · [How many simultaneous occupation crossings are counted by a real Hankel zero?](proofs/phase-05/crossings.md)

Real analytic additive Hankel squares with the stated decay. The determinant order equals the square of eigenspace dimension. Boundary jets alternate eigenvalue signs and give the leading coefficient. Absolute log-ratio residues count levels with strict endpoints.

[P5-HANKEL](#p5-hankel) · [P5-hankelData](glossary.md#p5-hankeldata) · [P5-FRED](glossary.md#p5-fred) · [edge](glossary.md#edge)

## P8-SEP

**Proposed** · [Does a known distinct-level gap remove the multiplicity penalty?](proofs/phase-08/separated.md)

Exact integer multiplicities, rational root-group means and sharp fixed-gap moment and preparation laws in the rectangular model. The gap prior excludes arbitrarily small splitting.

[P8-COUNT](#p8-count) · [P8-WIND](#p8-wind) · [P8-LOW](#p8-low) · [P8-COST](#p8-cost) · [P8-box](glossary.md#p8-box) · [circle](glossary.md#circle)

## P4-CIRCLE

**Proposed** · [Do the closed scalars determine signed spin, conjugation and a vacuum-energy state?](proofs/phase-04/circle.md)

Standard Euclidean collars in the smooth scalar Weyl class. Recover the antiunitary pairing, rotations and a unit cap eigenvector of energy $-c/12$ without assuming a simple vacuum.

[P4-CLOSED](#p4-closed) · [P4-RP](#p4-rp) · [P4-SEW](#p4-sew) · [P4-frame](glossary.md#p4-frame) · [P4-radial](glossary.md#p4-radial) · [P4-representation](glossary.md#p4-representation)

## P5-QUART

**Proposed** · [Which radial quartic oscillators carry the same marked Painlevé II data?](proofs/phase-05/quartic.md)

Exact graph over all pole sites of the solution. A fourth-power sum gives the accessory constant. The Flaschka–Newell reduction tracks the full sector normalization and local resonance line for arbitrary complex parameter.

[P5-FN](#p5-fn) · [P5-PII](#p5-pii) · [P5-SECTOR](#p5-sector) · [P5-LEVELT](#p5-levelt) · [P5-polarData](glossary.md#p5-polardata) · [P5-painleveData](glossary.md#p5-painlevedata) · [P5-sectorData](glossary.md#p5-sectordata) · [P5-regularData](glossary.md#p5-regulardata) · [P5-SHIM](glossary.md#p5-shim) · [P5-BCG](glossary.md#p5-bcg)

## P7-RINGS

**Proposed** · [Do two real angular traces locate hidden Painlevé I poles and identify their cubic oscillators?](proofs/phase-07/rings.md)

One quadrature, two calibrated radii. Fourier inversion, power sums, accessory coefficients and quantitative stability under separation and strip bounds. The measured annulus stays clear of poles.

[P5-CUBIC](#p5-cubic) · [P5-SHIM](glossary.md#p5-shim) · [P5-MAS](glossary.md#p5-mas)

## P6-FIBER

**Proposed** · [Does a unique uniformly gapped neutral ground on regular height rings force a fiber functor?](proofs/phase-06/fiber.md)

Every unitary fusion category. A pair limit with coherent spectator transport constructs a unitary fiber functor. In particular a category without one forces loss of the unscaled gap for unique neutral closed-path ground lines at a fixed interaction.

[P6-CUT](#p6-cut) · [P6-PATH](#p6-path) · [P6-SPIN](#p6-spin) · [P6-GAP](#p6-gap) · [P6-paths](glossary.md#p6-paths) · [P6-functor](glossary.md#p6-functor) · [P6-EJ](glossary.md#p6-ej)

## P6-MARK

**Proposed** · [Do scalar transport, fusion and exchange marks realize exactly the desired Drinfeld center?](proofs/phase-06/marked.md)

Arbitrary unitary fusion input. Necessary and sufficient branch criterion for a completely rational chiral realization of its center. Derives full faithfulness and exhaustion. No proof of feasibility for all inputs.

[P6-SCALAR](#p6-scalar) · [P6-CHIRAL](#p6-chiral) · [P6-INDEX](#p6-index) · [P6-chiraldata](glossary.md#p6-chiraldata) · [P6-paths](glossary.md#p6-paths) · [P6-MUG](glossary.md#p6-mug) · [P6-DHR](glossary.md#p6-dhr) · [P4-KLM](glossary.md#p4-klm) · [P6-KLINE](glossary.md#p6-kline) · [P6-UR0](glossary.md#p6-ur0)

## P2-G

**Proposed** · [Does a common but unknown complex twist multiplier destroy the spectral inverse?](proofs/phase-02/multipliers.md)

One sparse path works for analytic nonzero multipliers. Two heights at the same twist work for arbitrary shared factors. A smooth phase flat at zero can hide the orientation of a compact-boson spectrum.

[P2-S](#p2-s) · [P2-O](#p2-o) · [P2-R](#p2-r) · [P2-trace](glossary.md#p2-trace) · [P3-periods](glossary.md#p3-periods)

## P1-RP

**Proposed** · [Does calibrated spin convergence give positivity for every matched collared diagram?](proofs/phase-01/positivity.md)

Positive common cycle factors and the local smooth Weyl conversion, finite compatible closed limits and smooth Cauchy tests at lengths 1, 2, 4. Simultaneous seam approximation gives all neutral reflection tests without assuming continuum Hilbert sewing.

[P1-CAL](#p1-cal) · [P3-TRIPLE](#p3-triple) · [P3-NET](#p3-net) · [P3-COLLAR](#p3-collar) · [P4-CLOSED](#p4-closed) · [P4-RP](#p4-rp) · [replica](glossary.md#replica) · [P1-exterior](glossary.md#p1-exterior) · [P4-frame](glossary.md#p4-frame) · [P4-positive](glossary.md#p4-positive) · [P4-collared](glossary.md#p4-collared)

## P3-ANNULI

**Proposed** · [Can finitely many replica annuli control a small conformal replacement?](proofs/phase-03/annuli.md)

Uniform first Laurent coefficient selection, separation of the next chart scale, stability under simultaneous collared approximation and arbitrary finite repetition. No quantitative bound on the size of the library.

[P3-COLLAR](#p3-collar) · [P3-NET](#p3-net) · [P4-UNIF](glossary.md#p4-unif) · [P3-distance](glossary.md#p3-distance)

## P3-GRAPH

**Proposed** · [How does one compile a division grid to explicit permutations?](proofs/phase-03/graph.md)

Finite edge data with vertex gauge, inversion, simple face branching and explicit sphere slits. Includes standard-library constructors. A specified target requires its actual transports.

[P3-TRIPLE](#p3-triple) · [P3-NET](#p3-net) · [P3-SPHERE](#p3-sphere) · [P3-relative](glossary.md#p3-relative)

## P1-PLANE

**Proposed** · [Do open planar spin tests imply existence and smooth compatibility of all closed limits?](proofs/phase-01/planar.md)

One local substitution plus bounded, tight, locally Cauchy tensors on discs, annuli and pairs of pants with exact annular factorizations. Trial Weyl coefficient required. No continuum Hilbert structure or closed comparison is assumed.

[P1-REFINE](#p1-refine) · [P3-TRIPLE](#p3-triple) · [replica](glossary.md#replica) · [P1-cycle](glossary.md#p1-cycle) · [P4-frame](glossary.md#p4-frame) · [P3-relative](glossary.md#p3-relative)

## P2-U

**Proposed** · [Which scalar tests are necessary and sufficient for an ordinary oriented circle trace?](proofs/phase-02/circle.md)

On square lifts from pure spin states, width consistency and sector spectral radii recognize the entire joint spectrum, charge shift and vacuum multiplicity. A one-sequence modular test and the Virasoro test are separate. No all-genus or physical identification asserted.

[P2-P](#p2-p) · [P2-V](#p2-v) · [P2-trace](glossary.md#p2-trace) · [P2-row](glossary.md#p2-row) · [P2-width](glossary.md#p2-width) · [P2-modes](glossary.md#p2-modes)

## P3-FLAG

**Proposed** · [Which linear relations survive between marked tower counts?](proofs/phase-03/flags.md)

For every genus at least two and total degree, explicit two-generator actions realize each chain of block sizes and no others. The resulting integer flag submatrix is unimodular.

[P3-TRANSFER](#p3-transfer) · [P3-sums](glossary.md#p3-sums)

## P3-NECK

**Proposed** · [What do transferred replicas predict when one or more cylinders lengthen?](proofs/phase-03/neck.md)

Fixed finite graph, degree, vacuum and gap under Hilbert sewing with nonzero capped bases. Uniform twist bounds, all finite permutation groups and an independent two-point branched prediction for the transposition sector.

[P1-FRAME](#p1-frame) · [P3-TRANSFER](#p3-transfer) · [P3-LIFT](#p3-lift) · [P3-NET](#p3-net) · [P3-sums](glossary.md#p3-sums) · [circle](glossary.md#circle) · [P1-exterior](glossary.md#p1-exterior) · [P4-frame](glossary.md#p4-frame)

## P1-LIFT

**Proposed** · [When do the local factors and metric anomaly cancel on a lift?](proofs/phase-01/lifts.md)

P1-SEW on a common list gives P3-LIFT with explicit errors. Balancing all ordered cycle counts is necessary even against ancillary qubit bond ground states and characterizes unramified towers in this scope.

[P1-SEW](#p1-sew) · [P1-FRAME](#p1-frame) · [P3-LIFT](#p3-lift) · [replica](glossary.md#replica) · [P1-cycle](glossary.md#p1-cycle) · [P1-exterior](glossary.md#p1-exterior) · [P4-frame](glossary.md#p4-frame)

## P1-SHAPE

**Proposed** · [How do coordinate changes, arc motion and shrinking arcs affect the overlap?](proofs/phase-01/collisions.md)

Three-point chord law, sharp collision exponent at overlapping supports and finite rank obstruction on any bounded arc. The joint limit requires the specified moving error control.

[P1-FRAME](#p1-frame) · [P1-SEW](#p1-sew) · [P3-TRIPLE](#p3-triple) · [R1](#r1) · [replica](glossary.md#replica) · [operator](glossary.md#operator) · [P1-exterior](glossary.md#p1-exterior) · [P4-frame](glossary.md#p4-frame) · [JI](glossary.md#ji)

## P7-PAIR

**Proposed** · [What is the first interaction correction beyond the independently propagated one-pair state?](proofs/phase-07/connected.md)

Pure-wall crossover from the mixed static identity. A trace-class differential correction of order $\ell^{-1}$ and an $O(\ell^{-3/2})$ trace-norm remainder, uniform on compact cut and positive crossover sets.

[P7-EDGE](#p7-edge) · [P7-TRUNC](#p7-trunc) · [P7-SAD](#p7-sad) · [P7-front](glossary.md#p7-front) · [P7-KRS](glossary.md#p7-krs)

## P5-GAUGE

**Proposed** · [Which continuous jumps reduce to constant jumps by a common rational-logarithmic frame?](proofs/phase-05/rational-gauge.md)

Necessary and sufficient even rational log derivative, global meromorphic classification, finite scalar datum, local branches and composition. Maximality is relative to the specified rank-two common frame class.

[P5-RH](#p5-rh) · [P5-twoLines](glossary.md#p5-twolines) · [P5-sectorData](glossary.md#p5-sectordata)

## P8-POST

**Proposed** · [Can a noisy cluster be checked without a global separation assumption?](proofs/phase-08/posterior.md)

Exact integer count and prescribed accuracy of the mean on a certified window. Rational code and a one-sided variance test for distinct weights.

[P8-WIND](#p8-wind) · [P8-COUNT](#p8-count) · [P8-SEP](#p8-sep) · [P8-box](glossary.md#p8-box)

## P8-SPIN

**Proposed** · [Can one resolve signed spin counts with fewer simultaneous replicas?](proofs/phase-08/spin.md)

Finite positive residue moment boxes, certified angular aliases and polynomial integer decoding. Sharp maximal denominator orders for unrestricted and fixed bounded totals on the isolated angular menu.

[P8-COUNT](#p8-count) · [P8-WIND](#p8-wind) · [P8-SEP](#p8-sep) · [P8-RAW](#p8-raw) · [P3-TORUS](#p3-torus) · [P2-A](#p2-a) · [P2-trace](glossary.md#p2-trace) · [P2-sample](glossary.md#p2-sample) · [P8-box](glossary.md#p8-box) · [P3-periods](glossary.md#p3-periods)

## P4-FIELD

**Proposed** · [Do unpointed sewing amplitudes determine normalized geometric correlators?](proofs/phase-04/fields.md)

Any finite list of finite-energy states in disjoint chart germs on a compact surface, with a nondegenerate two-point pairing. Vacuum deletion, Weyl factors, adjoints and external sewings. No distributional or net axiom assumed.

[P4-CIRCLE](#p4-circle) · [P4-SEW](#p4-sew) · [P4-frame](glossary.md#p4-frame) · [P4-radial](glossary.md#p4-radial) · [P4-insertion](glossary.md#p4-insertion)

## P6-COLLAR

**Proposed** · [Do marked collared data and a local vacuum net have a joint realization?](proofs/phase-06/collar.md)

Conditional on the sewing and signed-circle implications for a common enlarged table. Closed tests for bounded collar removal, local preparation and causal exchange in a disk. Marked positivity by itself is insufficient.

[P4-SEW](#p4-sew) · [P4-CIRCLE](#p4-circle) · [P6-NET](#p6-net) · [P6-CONE](#p6-cone) · [P4-collared](glossary.md#p4-collared) · [P6-cylinder](glossary.md#p6-cylinder) · [P2-trace](glossary.md#p2-trace)

## P4-SPAN

**Proposed** · [Does the reconstructed symmetry group explain exactly the states accessible to unmarked pieces?](proofs/phase-04/symmetry.md)

Compact stabilizer of the complete collared representation. Invariant-span equality for arbitrary fixed input and output lists, and generation of all finite-dimensional group types by grades and duals.

[P4-SEW](#p4-sew) · [P4-PROJECT](#p4-project) · [P4-ORBIT](#p4-orbit) · [P4-CIRCLE](#p4-circle) · [P4-diagrams](glossary.md#p4-diagrams) · [P4-representation](glossary.md#p4-representation)

## P8-NET

**Proposed** · [Can one certify smooth closed amplitudes with log-squared replica degree at fixed geometry?](proofs/phase-08/interpolation.md)

Tensor interpolation of the exact Hilbert kernel for displaced simple branch points, with all grid words in one passport. Requires a geometric degree certificate, exterior norm, frame data and finite readout errors.

[P3-NET](#p3-net) · [P4-CIRCLE](#p4-circle) · [P4-ANNULUS](#p4-annulus) · [P4-representation](glossary.md#p4-representation) · [P4-frame](glossary.md#p4-frame) · [P4-radial](glossary.md#p4-radial) · [P3-relative](glossary.md#p3-relative)

## P8-TILE

**Proposed** · [Can all closed contractions of a single four-point vertex be exact replica covers?](proofs/phase-08/tile.md)

A rational four-holed sphere and its adjoint tile arbitrary directed matchings with integral tube lengths and rational twists. Exact degree, bra-to-ket algorithm and graph-independent local Weyl replacement per simple point.

[P3-TORUS](#p3-torus) · [P3-TRIPLE](#p3-triple) · [P4-CIRCLE](#p4-circle) · [P1-FRAME](#p1-frame) · [P8-squareDiagram](glossary.md#p8-squarediagram) · [P4-radial](glossary.md#p4-radial) · [P3-relative](glossary.md#p3-relative) · [P4-frame](glossary.md#p4-frame)

## P7-NLS

**Proposed** · [Can intensities on two curves in one nonlinear wave forecast the hidden spikes of a second?](proofs/phase-07/waves.md)

Conditional on the calibrated Bertola–Tovbis maps and error windows. Positions, outer subleading intensity, cubic oscillators, peak and nodal localization. Explicit precision to reach a fraction of the inner length scale.

[P7-RINGS](#p7-rings) · [P5-CUBIC](#p5-cubic) · [P7-BT](glossary.md#p7-bt) · [P5-MAS](glossary.md#p5-mas)

## P6-GAPPED

**Proposed** · [Which categories admit a fixed gapped neutral model on the whole closed height ring?](proofs/phase-06/pair-model.md)

For all unitary fusion categories, existence is equivalent to unitary fiber coherence, a finite algebraic test. Gives a range-two commuting word projector on success and an integral counterexample. No critical or joint-puncture claim.

[P6-FIBER](#p6-fiber) · [P6-PATH](#p6-path) · [P6-paths](glossary.md#p6-paths) · [P6-functor](glossary.md#p6-functor)

## P6-ALIGN

**Proposed** · [Do the neighbouring cut factorizations use one common fiber functor?](proofs/phase-06/align.md)

Four arcs from the five-block neutral state. Faithful marginal slices give coherent individual left and right maps and their common gluing identity on three internal joins.

[P6-PATH](#p6-path) · [P6-FIVE](#p6-five) · [P6-CUT](#p6-cut) · [P6-FIBER](#p6-fiber) · [P6-paths](glossary.md#p6-paths) · [P6-functor](glossary.md#p6-functor)

## P6-QTEST

**Proposed** · [Which physically normalized charged products admit a local chiral extension?](proofs/phase-06/qtest.md)

Completely rational chiral base with its sectors, complete multiplicity lists and complex ordered products. Necessary and sufficient finite Q-system equations after the statistical-dimension conversion, giving an irreducible finite-index inclusion.

[P6-MARK](#p6-mark) · [P6-chiraldata](glossary.md#p6-chiraldata) · [P6-DHR](glossary.md#p6-dhr) · [P6-BKLR](glossary.md#p6-bklr) · [P6-QSYS](glossary.md#p6-qsys) · [P6-BKL](glossary.md#p6-bkl) · [P6-GUI](glossary.md#p6-gui) · [P6-LONGO](glossary.md#p6-longo)

## P3-LOG

**Proposed** · [Can an approximation error decrease exponentially in the replica degree?](proofs/phase-03/log.md)

On each compact set of smooth fixed-type moduli, logarithmic degree suffices for arbitrary small marked conformal error. Reuses finitely many collared pieces, only lengths 1, 2, 4. No effective uniform bound on the library size at degeneration.

[P3-ANNULI](#p3-annuli) · [P3-COLLAR](#p3-collar) · [P3-NET](#p3-net) · [P3-distance](glossary.md#p3-distance) · [P3-Tan](glossary.md#p3-tan) · [P3-TMET](glossary.md#p3-tmet)

## P3-COST

**Proposed** · [What is the degree cost of arbitrary marked geometry with simultaneous pinches?](proofs/phase-03/cost.md)

Two-sided bounds uniform in genus, ordered vertex marks and the entire punctured moduli space. At fixed accuracy the cost is comparable to topology plus the sum of reciprocal short lengths. Explicit inverse-square upper dependence on tanh of tolerance. No matching accuracy lower law claimed.

[P3-LOW](#p3-low) · [P3-BOUNDED](#p3-bounded) · [P3-CORRECT](#p3-correct) · [P3-PEAK](#p3-peak) · [P3-THICK](#p3-thick) · [P3-NET](#p3-net) · [P3-GRAPH](#p3-graph) · [P3-size](glossary.md#p3-size) · [P3-distance](glossary.md#p3-distance)

## P2-B

**Proposed** · [Can one mixed real readout per sampled height recover the full complex table without a thermal premise?](proofs/phase-02/menu.md)

Unbounded heights per width with an explicit divisor and conjugation rule. Forces full higher moment limits on pure spin data. The matching necessity argument allows arbitrary positive commuting rows at a fixed width.

[P2-T](#p2-t) · [P2-A](#p2-a) · [P2-P](#p2-p) · [P2-U](#p2-u) · [P2-row](glossary.md#p2-row) · [P2-width](glossary.md#p2-width)

## P3-FREE

**Proposed** · [Do the connected transfers stay free after forgetting all projections?](proofs/phase-03/free.md)

At each genus at least two and finite degree bound, an open dense set of bases including replica bases separates all ordered transfer words as functionals on continuous oriented conformal scalars. No physical span assumption.

[P3-TRANSFER](#p3-transfer) · [P3-FLAG](#p3-flag) · [P3-NET](#p3-net) · [P3-sums](glossary.md#p3-sums) · [P3-RR](glossary.md#p3-rr) · [P4-UNIF](glossary.md#p4-unif)

## P1-THERM

**Proposed** · [Do the local tests give all rectangular moments and the signed skew trace?](proofs/phase-01/thermal.md)

Conditional T1 for every fixed order. Common microscopic cycle tests of lengths 1, 2, 4 and ordinary cylinder sewing. Explicit size and denominator bounds (3) given error and local scale inputs.

[P1-SEW](#p1-sew) · [P1-LIFT](#p1-lift) · [P1-RADIAL](#p1-radial) · [P1-CAL](#p1-cal) · [R1](#r1) · [G1](#g1) · [P3-TORUS](#p3-torus) · [circle](glossary.md#circle) · [replica](glossary.md#replica) · [rectangle](glossary.md#rectangle) · [operator](glossary.md#operator) · [moments](glossary.md#moments) · [P3-periods](glossary.md#p3-periods) · [P2-trace](glossary.md#p2-trace) · [P1-exterior](glossary.md#p1-exterior)

## P7-PAR

**Proposed** · [Does the pure XXZ wall keep exact parity equality at the first subleading order?](proofs/phase-07/parity.md)

From the static germ (4.40), an explicit absolutely convergent coefficient at order $\ell^{-1}$ and $O(\ell^{-3/2})$ remainder. Strict negative sign if every limiting occupation lies below one half.

[P7-PAIR](#p7-pair) · [P7-EDGE](#p7-edge) · [P7-TRUNC](#p7-trunc) · [P7-X](#p7-x) · [P5-AENT](#p5-aent) · [P7-front](glossary.md#p7-front) · [P7-KRS](glossary.md#p7-krs) · [charge](glossary.md#charge)

## P7-SECT

**Proposed** · [Does conditioning on a rare XXZ edge charge produce a universal quantum state?](proofs/phase-07/rare-sectors.md)

Pure wall, bounded positive anisotropy and $4\Delta^2\ell\to\infty$ jointly. Each fixed charge yields a pure derivative Slater limit with a trace-norm rate and explicit charged sector amplitudes.

[P7-REM](#p7-rem) · [P7-STAT](#p7-stat) · [P7-SAD](#p7-sad) · [P7-PAIR](#p7-pair) · [P7-wall](glossary.md#p7-wall) · [P7-KRR](glossary.md#p7-krr) · [P7-Ai](glossary.md#p7-ai) · [charge](glossary.md#charge)

## P5-HIER

**Proposed** · [Does one higher Airy cut divisor determine the hierarchy order, times and Stokes data?](proofs/phase-05/hierarchy.md)

Any complex deformation times and nonzero thinning parameter in the fixed phase normalization. Recovers all finite data up to square-root sign. Direct Lenard recursion, square orders bounded by the hierarchy index squared and a real spectral count.

[P5-HANKEL](#p5-hankel) · [P5-RH](#p5-rh) · [P5-GAUGE](#p5-gauge) · [P5-SECTOR](#p5-sector) · [P5-CROSS](#p5-cross) · [P5-higher](glossary.md#p5-higher) · [P5-CCG](glossary.md#p5-ccg) · [P5-sectorData](glossary.md#p5-sectordata)

## P8-CIRCLE

**Proposed** · [Which finite noisy words certify all joint circle weights and counts through an energy cutoff?](proofs/phase-08/circle.md)

Conditional oriented thermal identification with cutoff and distinct-level gaps, measured square calibration and a bias rule. Modular heat supplies improved upper rates. Primary counts need separate null-relation tests.

[P8-SPIN](#p8-spin) · [P8-COUNT](#p8-count) · [P8-SEP](#p8-sep) · [P8-RAW](#p8-raw) · [P8-COST](#p8-cost) · [P8-LOW](#p8-low) · [P2-R](#p2-r) · [P2-N](#p2-n) · [P3-HECKE](#p3-hecke) · [circle](glossary.md#circle) · [P2-trace](glossary.md#p2-trace) · [P2-sample](glossary.md#p2-sample) · [P8-readout](glossary.md#p8-readout) · [P8-box](glossary.md#p8-box)

## P4-SPIN

**Proposed** · [Do smooth compatible calibrated spin limits already supply the whole collared representation?](proofs/phase-04/spin-sewing.md)

One ordered arc triple, complex calibrated limits at cycles of lengths 1, 2 and 4, scalar Weyl and Cauchy tests. Uses the simultaneous seam argument and derives heat tests without a prior Hilbert or reflection-positivity input.

[P1-CAL](#p1-cal) · [P1-RP](#p1-rp) · [P3-COLLAR](#p3-collar) · [P4-CLOSED](#p4-closed) · [P4-SEW](#p4-sew) · [P4-CIRCLE](#p4-circle) · [P4-FIELD](#p4-field) · [replica](glossary.md#replica) · [P3-relative](glossary.md#p3-relative) · [P4-frame](glossary.md#p4-frame) · [P4-collared](glossary.md#p4-collared) · [P4-representation](glossary.md#p4-representation)

## P4-OPE

**Proposed** · [Do the geometric state products converge and determine all coefficients?](proofs/phase-04/products.md)

Finite-energy fields, oriented charts, any genus and separated sewings. Full three-point coefficients up to coherent graded basis, absolute annular tails and crossing. No bounded point field assertion.

[P4-FIELD](#p4-field) · [P4-CIRCLE](#p4-circle) · [P4-SEW](#p4-sew) · [P4-insertion](glossary.md#p4-insertion) · [P4-expansion](glossary.md#p4-expansion)

## P7-CALC

**Proposed** · [Which marked sewing and scaling protocols act functorially on normalized analytic data?](proofs/phase-07/calculus.md)

Faithful symmetric monoidal evaluation modulo separating mixed tests. Projective norm and calibrated limit domains. Conditional prediction from compatible closed and local data under the III, IV, V and VI hypotheses.

[P3-LIFT](#p3-lift) · [P3-COLLAR](#p3-collar) · [P4-SEW](#p4-sew) · [P4-CIRCLE](#p4-circle) · [P4-FIELD](#p4-field) · [P5-DIV](#p5-div) · [P6-COLLAR](#p6-collar) · [P7-marked](glossary.md#p7-marked) · [P4-frame](glossary.md#p4-frame) · [P4-collared](glossary.md#p4-collared) · [replica](glossary.md#replica)

## P8-MESH

**Proposed** · [Which precision and sampling rates are sharp for bounded exterior functionals on a replica grid?](proofs/phase-08/mesh.md)

Exact Gram-matrix minimax error, matching single-mesh degree at a nonaligned coordinate and optimal log-power simultaneous sample count on a local cap family. Lower bounds are for arbitrary bounded exterior functionals.

[P8-NET](#p8-net) · [P8-DEG](#p8-deg) · [P4-frame](glossary.md#p4-frame) · [P4-representation](glossary.md#p4-representation)

## P8-WORD

**Proposed** · [How can the measured permutations be generated directly from a matching?](proofs/phase-08/compiler.md)

Explicit half-grid neighbours and ordered sheet banks for the square-tiled four-point experiment, including adjoint and angular conventions. A standard-library compiler is supplied.

[P8-TILE](#p8-tile) · [P3-TRIPLE](#p3-triple) · [P8-squareDiagram](glossary.md#p8-squarediagram) · [replica](glossary.md#replica) · [P3-relative](glossary.md#p3-relative)

## P6-SECT

**Proposed** · [Does a simple joint puncture gap control ordinary spin realizations?](proofs/phase-06/sectors.md)

At every finite size the regular closed path reading and every fiber functor spin reading preserve a unique unit ground and at least the joint gap. Source representation and bend comparison proved directly.

[P6-PATH](#p6-path) · [P6-GAPPED](#p6-gapped) · [P6-paths](glossary.md#p6-paths) · [P6-joint](glossary.md#p6-joint) · [P6-functor](glossary.md#p6-functor) · [P6-ANN](glossary.md#p6-ann) · [P6-L3](glossary.md#p6-l3)

## P6-NORMAL

**Proposed** · [What does the aligned fiber functor see on the same neutral vacuum?](proofs/phase-06/normal.md)

For a five-block neutral sequence, one common fiber functor on a subsequence gives a spin state converging after independent block embeddings to an explicit four-site tensor times ancillary pairs.

[P6-ALIGN](#p6-align) · [P6-PATH](#p6-path) · [P6-CUT](#p6-cut) · [P6-FIBER](#p6-fiber) · [P6-GAPPED](#p6-gapped) · [P6-paths](glossary.md#p6-paths) · [P6-functor](glossary.md#p6-functor)

## P6-ORIENT

**Proposed** · [Does a chiral center realization give the specified ordered holomorphic extension and conversely?](proofs/phase-06/orientation.md)

Arbitrary unitary fusion category, nontrivial separable chiral nets. Explicit right-adjoint Frobenius structure and charged product formula on a realizing branch. Holomorphic finite-index inclusion with the specified right modules implies the center target. Feasibility for every category remains open.

[P6-MARK](#p6-mark) · [P6-QTEST](#p6-qtest) · [P6-CHIRAL](#p6-chiral) · [P6-chiraldata](glossary.md#p6-chiraldata) · [P6-paths](glossary.md#p6-paths) · [P6-UR0](glossary.md#p6-ur0) · [P4-DMNO](glossary.md#p4-dmno) · [P6-MANIN](glossary.md#p6-manin) · [P6-REUT](glossary.md#p6-reut) · [P6-QSYS](glossary.md#p6-qsys) · [P6-LONGO](glossary.md#p6-longo) · [P4-KLM](glossary.md#p4-klm)

## P3-BOSON

**Proposed** · [Do fixed-rank compact-boson probes detect the ordered transfers?](proofs/phase-03/boson.md)

Under the explicit momentum-winding formula, complex linear independence on any finite set of oriented curves up to genus H at any target rank at least 2H. Includes normalized transfer words on the separating bases. No ensemble average.

[P3-TRANSFER](#p3-transfer) · [P3-FREE](#p3-free) · [P4-frame](glossary.md#p4-frame) · [P2-Nar](glossary.md#p2-nar) · [P3-Torelli](glossary.md#p3-torelli) · [P3-RR](glossary.md#p3-rr) · [P3-sums](glossary.md#p3-sums)

## P1-GRID

**Proposed** · [Can a single finite-spin sequence realize every fixed word with an explicit bias exponent?](proofs/phase-01/grid.md)

Construction from ordinary bosonic boundary sewing. Growing grid on qubit rings, prescribed countable and almost every literal cut, or increasing local dimensions. No claim for a fixed interaction or an effective grid size.

[P1-BLOCK](#p1-block) · [P1-FRAME](#p1-frame) · [P1-HOLES](#p1-holes) · [P1-SHAPE](#p1-shape) · [P3-TRIPLE](#p3-triple) · [P1-LIFT](#p1-lift) · [P1-THERM](#p1-therm) · [replica](glossary.md#replica) · [circle](glossary.md#circle) · [P1-exterior](glossary.md#p1-exterior) · [P4-frame](glossary.md#p4-frame) · [P1-BR2](glossary.md#p1-br2)

## P1-TEST

**Proposed** · [Which local estimates rule out the unique-vacuum false thermal table?](proofs/phase-01/witness.md)

A balanced contraction of degree at most four, a local norm bound, an independent sphere failure and a separate ultraviolet mismatch in the size-dependent growing-range P2-H example.

[P1-CAL](#p1-cal) · [P1-LOCAL](#p1-local) · [P1-SEW](#p1-sew) · [P1-FRAME](#p1-frame) · [P1-THERM](#p1-therm) · [P2-K](#p2-k) · [P2-H](#p2-h) · [replica](glossary.md#replica) · [rectangle](glossary.md#rectangle) · [P1-cycle](glossary.md#p1-cycle) · [P4-frame](glossary.md#p4-frame)

## P1-UNIFORM

**Proposed** · [Does convergence at fixed square words extend to growing indices?](proofs/phase-01/uniform.md)

Weighted absolute convergence on all sublattices for every weight parameter above the top thermal weight. A sharp relative rectangular criterion and pure-state obstruction at the endpoint.

[P2-T](#p2-t) · [R1](#r1) · [P1-THERM](#p1-therm) · [replica](glossary.md#replica) · [circle](glossary.md#circle) · [P3-periods](glossary.md#p3-periods) · [moments](glossary.md#moments)

## P7-X1

**Proposed** · [Can free inhomogeneous counts predict the pure-wall XXZ charged moments and their parity mismatch?](proofs/phase-07/xxz.md)

The mixed germ is supplied by the spin calculation. All integer charged limits are a root product of ordinary free counts. At filling one their first parity discrepancy is a differential functional of the free counting law, negative if the largest occupation is below one half.

[P7-STAT](#p7-stat) · [P7-REM](#p7-rem) · [P7-SAD](#p7-sad) · [P7-TRUNC](#p7-trunc) · [P7-EDGE](#p7-edge) · [P7-X](#p7-x) · [P7-PAR](#p7-par) · [P7-front](glossary.md#p7-front) · [P7-wall](glossary.md#p7-wall) · [P7-KRS](glossary.md#p7-krs) · [P5-weight](glossary.md#p5-weight) · [charge](glossary.md#charge) · [BC](glossary.md#bc)

## P7-RPAR

**Proposed** · [Does the parity mismatch retain a sign and relative rate at fixed interaction?](proofs/phase-07/rare-parity.md)

The pure XXZ wall at bounded positive anisotropy with $4\Delta^2\ell\to\infty$ has discrepancy $-2\det M_2/((4\Delta^2)^3\ell^4)$ to relative error $O((4\Delta^2\ell)^{-1})$. The interaction factor is retained before taking any tail bound.

[P7-SECT](#p7-sect) · [P7-STAT](#p7-stat) · [P7-SAD](#p7-sad) · [P7-TRUNC](#p7-trunc) · [P7-EDGE](#p7-edge) · [P7-X](#p7-x) · [P7-wall](glossary.md#p7-wall) · [P7-KRR](glossary.md#p7-krr) · [charge](glossary.md#charge)

## P7-UB

**Proposed** · [Can the polarized saddle estimate remain uniform when the individual scattering factors degenerate?](proofs/phase-07/uniform-saddle.md)

All nonnegative $2\Delta\ell$ and Bernoulli fillings. Complementary Cauchy minors, Gaussian bounds and a two-scale analytic estimate give a summable $O(\ell^{-1})$ amplitude error and superalgebraic truncation tail.

[P7-STAT](#p7-stat) · [P7-SAD](#p7-sad) · [P7-EDGE](#p7-edge) · [P7-SECT](#p7-sect) · [P7-wall](glossary.md#p7-wall) · [P7-KRS](glossary.md#p7-krs)

## P5-GFUN

**Proposed** · [Can the large-gap deformation be uniform across a drop in spectral degree?](proofs/phase-05/gap-phase.md)

Unit-amplitude higher Airy phases. Explicit scalar phase, contour orientations, two endpoint coordinates and uniform decay for the full nonnegative coefficient simplex, also compact lower real deformations at fixed leading degree.

[P5-RH](#p5-rh) · [P5-HIER](#p5-hier) · [P5-gap](glossary.md#p5-gap) · [P5-twoLines](glossary.md#p5-twolines) · [P5-CCG](glossary.md#p5-ccg)

## P5-ASYM

**Proposed** · [Does the pure nonlinear hierarchy already force the large-gap logarithmic power?](proofs/phase-05/hierarchy-tail.md)

Any real-ray solution on the stated leading branch. An independent differential-equation argument proves an all-orders expansion and the logarithmic coefficient, leaving affine scalar terms free.

[P5-HIER](#p5-hier) · [P5-higher](glossary.md#p5-higher) · [P5-CCG](glossary.md#p5-ccg)

## P8-SEW

**Proposed** · [Which closed scalar measurements certify a specified contraction of joint-grade tensors?](proofs/phase-08/sew.md)

Several independent seams, possible self-gluing, additive complex errors and sharp factorial determinant tails with a total cylinder order. The physical supply of the smooth values is additional.

[P4-SEW](#p4-sew) · [P4-CIRCLE](#p4-circle) · [P8-CIRCLE](#p8-circle) · [P8-COUNT](#p8-count) · [P8-SEP](#p8-sep) · [P8-LOW](#p8-low) · [P4-representation](glossary.md#p4-representation) · [P4-radial](glossary.md#p4-radial) · [circle](glossary.md#circle) · [P8-box](glossary.md#p8-box) · [P4-diagrams](glossary.md#p4-diagrams)

## P8-NORM

**Proposed** · [Can the unknown exterior norm for surface interpolation be bounded by replica data?](proofs/phase-08/norm.md)

A fixed auxiliary double on a planar region, its unramified pullback and sphere and torus bounds. Requires the specified geometric certificate and frame conversions, with no supplied modulus on moduli space.

[P8-NET](#p8-net) · [P8-CIRCLE](#p8-circle) · [P3-COLLAR](#p3-collar) · [P3-TRIPLE](#p3-triple) · [P4-SEW](#p4-sew) · [P4-representation](glossary.md#p4-representation) · [P4-frame](glossary.md#p4-frame) · [P4-UNIF](glossary.md#p4-unif) · [circle](glossary.md#circle)

## P4-DEFECT

**Proposed** · [Which extra closed measurements determine an assigned defect theory and its relations?](proofs/phase-04/defects.md)

Specified bosonic decorated boundary types, collars and complete mixed matchings. Scalar tests for relations, coherent norm comparisons and explicit invisible line and background-source examples.

[P4-SPIN](#p4-spin) · [P4-SEW](#p4-sew) · [P4-collared](glossary.md#p4-collared) · [P4-representation](glossary.md#p4-representation) · [P4-CA1](glossary.md#p4-ca1)

## P4-MOBIUS

**Proposed** · [Does geometric sewing force nonnegative left and right weights?](proofs/phase-04/mobius.md)

Finite-energy core of the sphere-normalized construction. Translation and special conformal germ matrices, two commuting global conformal Lie algebras, positive light energies and a separate simple-vacuum test.

[P4-CIRCLE](#p4-circle) · [P4-FIELD](#p4-field) · [P4-OPE](#p4-ope) · [P4-radial](glossary.md#p4-radial) · [P4-expansion](glossary.md#p4-expansion) · [P2-trace](glossary.md#p2-trace)

## P7-CP

**Proposed** · [Which polarized analytic tables describe physical transfers with arbitrary spectators?](proofs/phase-07/channels.md)

Normal unital completely positive maps on marked type I spaces. Exact scalar kernel tests, composition, multiplicative domain, support, unitary equivalence and the normalized limit criterion for trace inputs.

[P7-CALC](#p7-calc) · [P6-COLLAR](#p6-collar) · [P7-marked](glossary.md#p7-marked) · [P4-collared](glossary.md#p4-collared)

## P7-CONF

**Proposed** · [When does physical scaling commute with normalized auxiliary transport through coalescing poles?](proofs/phase-07/confluence.md)

Necessary and sufficient primitive criterion on all framed subpaths at bounded variation, finite-rank limiting recipes and smaller-scale variations. Explicit regular-singular approximants to every P5-SECTOR infinity frame with a convergence rate.

[P7-CALC](#p7-calc) · [P5-SECTOR](#p5-sector) · [P5-DIV](#p5-div) · [P7-confluent](glossary.md#p7-confluent) · [P7-marked](glossary.md#p7-marked)

## P6-JOINTGAP

**Proposed** · [Can the unscaled joint gap stay positive on a nontrivial fusion chain?](proofs/phase-06/joint.md)

Every nontrivial unitary fusion category, fixed site and word interaction with simple joint unit ground. The unscaled gap tends to zero without heat assumptions. Five-block compactness and clustering imply an inverse-length upper bound, with a nonunit excitation if the whole height reading remains gapped.

[P6-SECT](#p6-sect) · [P6-NORMAL](#p6-normal) · [P6-ALIGN](#p6-align) · [P6-GAPPED](#p6-gapped) · [P6-SPIN](#p6-spin) · [P6-GAP](#p6-gap) · [P6-joint](glossary.md#p6-joint) · [P6-paths](glossary.md#p6-paths) · [P6-PR1](glossary.md#p6-pr1)

## P3-PRODUCT

**Proposed** · [Which identities of calibrated products and ratios hold on all compact-boson probes?](proofs/phase-03/products.md)

Under the displayed bosonic formula, products of distinct multisets up to total genus H are independent at rank at least 2H. Exact formal criterion for monomial ratios, including nontrivial connected unramified projections.

[P3-BOSON](#p3-boson) · [P3-RR](glossary.md#p3-rr) · [P3-Torelli](glossary.md#p3-torelli) · [P2-Nar](glossary.md#p2-nar)

## P2-I

**Proposed** · [At which copy count can reflection change a finite overlap or a calibrated continuum scalar?](proofs/phase-02/first-orientation.md)

Among all ordered finite words the first possible nonreal contraction is at five copies. Among unmarked oriented closed source scalars it is at six, with an explicit elliptic three-point cover and a two-boson probe.

[P3-TRIPLE](#p3-triple) · [P3-BOSON](#p3-boson) · [replica](glossary.md#replica) · [P4-frame](glossary.md#p4-frame) · [P3-RR](glossary.md#p3-rr) · [P2-LMF](glossary.md#p2-lmf) · [P2-Nar](glossary.md#p2-nar)

## P1-MOVE

**Proposed** · [Can cycles on disjoint sheets move to different nearby grid points?](proofs/phase-01/move.md)

A source-local Weyl conversion for arbitrary finite grids under P1-GRID, and convergence for disjoint collisions on continuous smooth metric families. The target discs need not remain disjoint.

[P1-GRID](#p1-grid) · [P1-BLOCK](#p1-block) · [P1-FRAME](#p1-frame) · [P1-SHAPE](#p1-shape) · [P3-TRIPLE](#p3-triple) · [P3-NET](#p3-net) · [replica](glossary.md#replica) · [P1-exterior](glossary.md#p1-exterior) · [P4-frame](glossary.md#p4-frame)

## P7-RARE

**Proposed** · [Does the XXZ parity mismatch have a controlled exponentially small moving-cut asymptotic?](proofs/phase-07/rare.md)

Physical pure wall. With $s=d^2$ and $1\ll d\le\ell^{1/48}$, the leading term is $-4\kappa^2e^{-8d^3/3}/(8192\pi^2\ell d^{12})$ with two further relative coefficients and a uniform remainder.

[P7-X1](#p7-x1) · [P7-PAR](#p7-par) · [P7-PAIR](#p7-pair) · [P7-EDGE](#p7-edge) · [P7-SAD](#p7-sad) · [P7-TRUNC](#p7-trunc) · [P7-Ai](glossary.md#p7-ai) · [P7-front](glossary.md#p7-front) · [charge](glossary.md#charge)

## P7-FLOW

**Proposed** · [Does a normalized KdV wave at one time determine the charged XXZ crossover?](proofs/phase-07/crossover.md)

The continuum scale equation is KdV in similarity coordinates. At any calibrated nonzero coupling the wave poles recover the profile via P5-AIRY. A second construction fixes the endpoint hierarchy by exponential one-body boundary data.

[P7-X1](#p7-x1) · [P7-KDV](#p7-kdv) · [P5-AENT](#p5-aent) · [P5-AIRY](#p5-airy) · [P7-wave](glossary.md#p7-wave) · [P7-front](glossary.md#p7-front) · [P5-weight](glossary.md#p5-weight) · [BE](glossary.md#be)

## P5-MATCH

**Proposed** · [Which matrix coefficient survives the two endpoint matchings in a higher gap?](proofs/phase-05/gap-matching.md)

Explicit Airy matrices, contour orientation, small-norm estimates and the first diagonal residue with a uniform quadratic remainder, also through loss of highest degree. Includes a boundary estimate at the centre for the signed determinants.

[P5-GFUN](#p5-gfun) · [P5-gap](glossary.md#p5-gap) · [P5-AIMATCH](glossary.md#p5-aimatch)

## P8-SEWLOW

**Proposed** · [Are the joint cylinder order and precision losses necessary even on known spectra?](proofs/phase-08/sew-lower.md)

Sharp asymptotic total-degree, noise and sign shot costs for a linear closed-diagram oracle. Hard pairs remain small after fixed collar shortening. The high-temperature heat bound gives a sharp leading constant in the stated spectral classes.

[P8-SEW](#p8-sew) · [P8-LOW](#p8-low) · [P8-RAW](#p8-raw) · [P8-CIRCLE](#p8-circle) · [P8-SEP](#p8-sep) · [P8-box](glossary.md#p8-box) · [P4-diagrams](glossary.md#p4-diagrams)

## P8-CAL

**Proposed** · [Can raw replica signs certify the calibrated surface values without knowing their sizes?](proofs/phase-08/calibration.md)

Explicit inverse-pair and matching-sphere budgets, posterior error at unknown amplitude, dimension-only divisor floors and conditional links to microscopic torus rates.

[P1-CAL](#p1-cal) · [P8-NET](#p8-net) · [P8-NORM](#p8-norm) · [P3-SPHERE](#p3-sphere) · [R1](#r1) · [P8-RAW](#p8-raw) · [P1-THERM](#p1-therm) · [P2-T](#p2-t) · [P2-U](#p2-u) · [P2-H](#p2-h) · [P2-K](#p2-k) · [P4-frame](glossary.md#p4-frame) · [P2-row](glossary.md#p2-row) · [P2-width](glossary.md#p2-width) · [P8-readout](glossary.md#p8-readout) · [replica](glossary.md#replica)

## P4-CHARGE

**Proposed** · [Can the raw spin ratios fix the only possible smooth Weyl coefficient?](proofs/phase-04/coefficient.md)

Any trial passing the fixed-word tests has the coefficient determined by (20). Heat and signed positive light spectrum are derived. Includes a vacuum multiplicity test and the zero-coefficient case.

[P4-SPIN](#p4-spin) · [P3-TORUS](#p3-torus) · [P3-LIFT](#p3-lift) · [P4-CIRCLE](#p4-circle) · [P4-MOBIUS](#p4-mobius) · [P2-R](#p2-r) · [R1](#r1) · [P4-frame](glossary.md#p4-frame) · [P3-periods](glossary.md#p3-periods) · [rectangle](glossary.md#rectangle) · [P2-trace](glossary.md#p2-trace)

## P4-JET

**Proposed** · [Does continuity imply finite jets and the positive conformal modes?](proofs/phase-04/jets.md)

Centred holomorphic embeddings on the finite-energy core. Derive finite-jet representations, the two nonnegative mode algebras and translation brackets, with adjoints. Mixed large indices are separate.

[P4-MOBIUS](#p4-mobius) · [P4-OPE](#p4-ope) · [P4-FIELD](#p4-field) · [P4-radial](glossary.md#p4-radial) · [P2-modes](glossary.md#p2-modes)

## P4-INDEX

**Proposed** · [Can the unmarked modular-invariant vacuum be the smaller word net?](proofs/phase-04/index-obstruction.md)

A specified rational character asymptotic and two-interval formula force index one. A separate thermal obstruction applies to two simultaneously scalar-modular nested vacuum traces.

[P4-CIRCLE](#p4-circle) · [P4-MOBIUS](#p4-mobius) · [P4-frame](glossary.md#p4-frame) · [P4-L75](glossary.md#p4-l75) · [P4-KLM](glossary.md#p4-klm) · [P6-PR1](glossary.md#p6-pr1)

## P7-FUSE

**Proposed** · [How do collar residues transfer individual fusion coefficients and boundary changes?](proofs/phase-07/fusion.md)

Separated marked seams with positive fixed collars. Commuting residues, one generic ray, and explicit information loss at coincident energies. Finite changes of block basis require a joint span and marked paths.

[P7-CALC](#p7-calc) · [P7-CP](#p7-cp) · [P4-SEW](#p4-sew) · [P4-OPE](#p4-ope) · [P7-marked](glossary.md#p7-marked) · [P4-collared](glossary.md#p4-collared)

## P7-PULSE

**Proposed** · [Does a solvable finite pulse converge to the fully phased linear-crossing connection?](proofs/phase-07/pulse.md)

Allen–Eberly to Landau–Zener in matched real-ray frames. Three regular singularities coalesce. Exact survival and transfer amplitudes, algebraic rate and an exponentially small survival correction after analytic normalization.

[P7-CONF](#p7-conf) · [P7-confluent](glossary.md#p7-confluent) · [P7-TV](glossary.md#p7-tv) · [P7-GAUSS](glossary.md#p7-gauss) · [P7-GAMMA](glossary.md#p7-gamma)

## P3-ACTION

**Proposed** · [Which dessin actions preserve the physical normalizations?](proofs/phase-03/actions.md)

Exact criteria for finite, local-factor and calibrated universal probes. Galois conjugation preserves algebraic towers but, outside identity and complex conjugation, fails even continuity on a nonconstant amplitude. Explicit eight-copy strict inequality under positive central charge and modular inversion.

[P3-TRIPLE](#p3-triple) · [P3-LIFT](#p3-lift) · [P3-PRODUCT](#p3-product) · [P3-JOINT](#p3-joint) · [replica](glossary.md#replica) · [P4-frame](glossary.md#p4-frame) · [SV](glossary.md#sv) · [circle](glossary.md#circle)

## P2-NINE

**Proposed** · [At relative lengths one, two and four, when can a calibrated unmarked source first distinguish orientation?](proofs/phase-02/nine.md)

The sharp threshold is nine. Includes finite small-degree enumeration, a signed cochain certificate for the nine-sheet torus, and exact integer reproduction code. Uses a two-boson separation probe.

[P2-I](#p2-i) · [P2-PL](#p2-pl) · [P3-TRIPLE](#p3-triple) · [P3-BOSON](#p3-boson) · [replica](glossary.md#replica) · [P4-frame](glossary.md#p4-frame) · [P3-relative](glossary.md#p3-relative)

## P2-UNIFORM

**Proposed** · [At which uniform torus degrees can the raw and continuum signals first be nonreal?](proofs/phase-02/uniform.md)

The square family starts at 20 copies for finite words and 24 for scalar tori. The two triangular families start at 18 and 36 respectively. Includes a separate Gaussian-integer check on qubits.

[P3-TORUS](#p3-torus) · [P3-TRIPLE](#p3-triple) · [P3-BOSON](#p3-boson) · [P2-I](#p2-i) · [replica](glossary.md#replica) · [P3-relative](glossary.md#p3-relative) · [P4-frame](glossary.md#p4-frame)

## P1-SLOTS

**Proposed** · [Can a single fixed-dimensional spin sequence cover every literal macroscopic cut?](proofs/phase-01/slots.md)

Under the ordinary boundary sewing and closed continuity hypotheses of P1-MOVE. Explicit local two-slot isometries, uniform bias on separated triples and all fixed words. No restriction to aligned cuts.

[P1-GRID](#p1-grid) · [P1-MOVE](#p1-move) · [P1-BLOCK](#p1-block) · [P1-LOCAL](#p1-local) · [P1-SHAPE](#p1-shape) · [P1-THERM](#p1-therm) · [P1-CAL](#p1-cal) · [replica](glossary.md#replica) · [P1-cycle](glossary.md#p1-cycle) · [P1-exterior](glossary.md#p1-exterior) · [P4-frame](glossary.md#p4-frame)

## P7-DIL

**Proposed** · [Does the physical XXZ crossover have an explicit action on the auxiliary spectral singularities?](proofs/phase-07/dilation.md)

Scale dilation moves the poles of finite step profiles isomonodromically and gives a polynomial evolution with fixed jump in a moving coordinate. Simultaneous free step reservoir and interacting charged error $O_n(N^{-1}+\ell^{-1})$. Pole cancellation and condensation are distinct limits.

[P7-JUMP](#p7-jump) · [P7-CONF](#p7-conf) · [P7-KDV](#p7-kdv) · [P7-FLOW](#p7-flow) · [P7-X1](#p7-x1) · [P7-SAD](#p7-sad) · [P7-EDGE](#p7-edge) · [P7-jumpData](glossary.md#p7-jumpdata) · [P7-wave](glossary.md#p7-wave) · [P7-front](glossary.md#p7-front) · [P7-confluent](glossary.md#p7-confluent) · [charge](glossary.md#charge)

## P5-GAPDER

**Proposed** · [How do normalized higher Airy gaps and signed factors vary with the cut and lower times?](proofs/phase-05/gap-derivatives.md)

Uniform first two terms of the cut derivative and the signed-factor connection ratio, plus exact spectral variation and vanishing absolute error for each lower-time derivative after polynomial subtraction.

[P5-GFUN](#p5-gfun) · [P5-MATCH](#p5-match) · [P5-RH](#p5-rh) · [P5-HANKEL](#p5-hankel) · [P5-gap](glossary.md#p5-gap) · [P5-twoLines](glossary.md#p5-twolines)

## P4-SELECT

**Proposed** · [Can the open planar tests and the raw determination of the Weyl coefficient be used acyclically?](proofs/phase-04/selection.md)

P1-REFINE and P1-PLANE at a fixed trial suffice. The raw candidate is a downstream necessity or independent screening value. Positive inverse-pair replacement is proved for closed limits only.

[P1-REFINE](#p1-refine) · [P1-PLANE](#p1-plane) · [P1-RP](#p1-rp) · [P1-CAL](#p1-cal) · [P4-SPIN](#p4-spin) · [P4-CHARGE](#p4-charge) · [P4-frame](glossary.md#p4-frame) · [replica](glossary.md#replica)

## P4-VIR

**Proposed** · [Does the Weyl anomaly give both Virasoro central terms in the product basis?](proofs/phase-04/virasoro.md)

Smooth conformal sewing and finite-energy geometric states. A two-sided deformed-disc identity gives the opposite-mode brackets and the commuting pair with charges equal to the Weyl coefficient.

[P4-CIRCLE](#p4-circle) · [P4-FIELD](#p4-field) · [P4-OPE](#p4-ope) · [P4-MOBIUS](#p4-mobius) · [P4-JET](#p4-jet) · [P4-ANNULUS](#p4-annulus) · [P4-radial](glossary.md#p4-radial) · [P4-expansion](glossary.md#p4-expansion) · [P2-modes](glossary.md#p2-modes)

## P1-GROUND

**Proposed** · [Can all calibrated amplitudes and the usual raw powers coexist with incorrect dynamics?](proofs/phase-01/ground.md)

Under ordinary boundary sewing, a finite library of position- and size-dependent bounded-range qubit projectors gives unique ground states with every fixed-word limit and exponentially many near-zero levels. No fixed translation-invariant interaction.

[P1-BLOCK](#p1-block) · [P1-GRID](#p1-grid) · [P1-MOVE](#p1-move) · [P1-SLOTS](#p1-slots) · [P1-CLOCK](#p1-clock) · [P1-PROGRAM](#p1-program) · [P1-SHAPE](#p1-shape) · [P1-CAL](#p1-cal) · [P1-LIFT](#p1-lift) · [P1-THERM](#p1-therm) · [replica](glossary.md#replica) · [circle](glossary.md#circle) · [P1-exterior](glossary.md#p1-exterior) · [P4-frame](glossary.md#p4-frame)

## P5-CONST

**Proposed** · [Which absolute connection constant fixes the unit-amplitude higher Airy hierarchy?](proofs/phase-05/gap-constant.md)

Uniform large-gap formula, lower-time independence in a specified polynomial frame, degree degeneration to the ordinary Airy constant, and both signed factors. The predicted log power differs for higher orders from arXiv:1902.05595v2 (1.14).

[P5-GFUN](#p5-gfun) · [P5-GAPDER](#p5-gapder) · [P5-RH](#p5-rh) · [P5-gap](glossary.md#p5-gap) · [P5-CCG](glossary.md#p5-ccg) · [P5-DIK](glossary.md#p5-dik)

## P4-WARD

**Proposed** · [Do the geometric modes satisfy the primary and descendant field identities?](proofs/phase-04/ward.md)

Derivative rules, all mode commutators and bilinear inversion on finite external states. Joint real analyticity in separated translation charts from normally convergent expansions.

[P4-FIELD](#p4-field) · [P4-OPE](#p4-ope) · [P4-MOBIUS](#p4-mobius) · [P4-JET](#p4-jet) · [P4-VIR](#p4-vir) · [P4-expansion](glossary.md#p4-expansion) · [P2-modes](glossary.md#p2-modes)

## P2-L

**Proposed** · [Do the torus-only, microscopic and smooth sewing routes give the same signed spectrum?](proofs/phase-02/agreement.md)

Downstream comparison at common ordered cuts. Equates the signed sectors, absolute scale, Weyl charge, vacuum multiplicity and graded towers. Smooth sewing supplies extra structure.

[P2-P](#p2-p) · [P2-U](#p2-u) · [P2-T](#p2-t) · [P2-C](#p2-c) · [P2-V](#p2-v) · [P1-THERM](#p1-therm) · [P3-TORUS](#p3-torus) · [P4-SPIN](#p4-spin) · [P4-CIRCLE](#p4-circle) · [P4-CHARGE](#p4-charge) · [P4-MOBIUS](#p4-mobius) · [P4-VIR](#p4-vir) · [P2-trace](glossary.md#p2-trace) · [P2-width](glossary.md#p2-width) · [circle](glossary.md#circle) · [P3-periods](glossary.md#p3-periods) · [P4-frame](glossary.md#p4-frame)

## P8-CHART

**Proposed** · [Does one four-ended sphere tensor determine all finite-cutoff field products and conformal modes?](proofs/phase-08/charts.md)

Canonical geometric product coefficients including descendants, antiunitary pairing and both Virasoro actions in the same graded basis. Two triangular inversions, a bilinear form and a finite jet log at a known cutoff, with explicit error propagation.

[P8-TILE](#p8-tile) · [P4-FIELD](#p4-field) · [P4-OPE](#p4-ope) · [P4-MOBIUS](#p4-mobius) · [P4-JET](#p4-jet) · [P4-VIR](#p4-vir) · [P4-CIRCLE](#p4-circle) · [P4-radial](glossary.md#p4-radial) · [P8-squareDiagram](glossary.md#p8-squarediagram) · [P4-expansion](glossary.md#p4-expansion) · [P2-modes](glossary.md#p2-modes)

## P4-STRESS

**Proposed** · [Do the geometric stress descendants realize the recovered Virasoro modes?](proofs/phase-04/stress.md)

Matrix elements at separated points and radially damped products. Vacuum translation, Ward brackets and two complementary Laurent expansions determine the two stress fields including the central term.

[P4-CIRCLE](#p4-circle) · [P4-MOBIUS](#p4-mobius) · [P4-OPE](#p4-ope) · [P4-VIR](#p4-vir) · [P4-WARD](#p4-ward) · [P4-expansion](glossary.md#p4-expansion) · [P2-modes](glossary.md#p2-modes)

## P4-SMEAR

**Proposed** · [Do the geometric products yield closable fields after spacetime smearing?](proofs/phase-04/smearing.md)

A crossed reflected sphere expansion bounds the growth of each fixed input column. Gives smooth outputs, translation action and a dense adjoint domain, without an energy-band operator bound.

[P4-CIRCLE](#p4-circle) · [P4-MOBIUS](#p4-mobius) · [P4-OPE](#p4-ope) · [P4-JET](#p4-jet) · [P4-VIR](#p4-vir) · [P4-WARD](#p4-ward) · [P4-expansion](glossary.md#p4-expansion) · [P4-testfield](glossary.md#p4-testfield)

## P2-Z

**Proposed** · [Does a projected or neutral-sector trace support the scalar charge calibration?](proofs/phase-02/sectors.md)

A known turn matrix with common normalization yields a corrected derivative formula. Even-momentum projection of the compact boson gives a strict failure of scalar calibration. No identification of a particular neutral net.

[P2-Y](#p2-y) · [P2-L](#p2-l) · [P2-R](#p2-r) · [P2-F](#p2-f) · [P2-trace](glossary.md#p2-trace) · [P2-Orb](glossary.md#p2-orb) · [P2-Nar](glossary.md#p2-nar)

## P8-RATIO

**Proposed** · [Which auxiliary observations cancel all local factors on four-point replica diagrams?](proofs/phase-08/quotient.md)

A square, its index-two calibration and one reflected double for all positive-length graphs at a fixed mesh. Additive errors include odd vertex counts, complex zeros and local phase witnesses.

[P8-TILE](#p8-tile) · [P8-CHART](#p8-chart) · [P8-SEW](#p8-sew) · [P8-CAL](#p8-cal) · [P1-FRAME](#p1-frame) · [P1-SEW](#p1-sew) · [P1-CAL](#p1-cal) · [P4-SEW](#p4-sew) · [P4-frame](glossary.md#p4-frame) · [P4-representation](glossary.md#p4-representation) · [P1-cycle](glossary.md#p1-cycle) · [P8-squareDiagram](glossary.md#p8-squarediagram)

## P4-WEAK

**Proposed** · [Do the geometric cylinder smears exchange at spacelike separation and prepare a dense vacuum orbit?](proofs/phase-04/weak-locality.md)

Distributional exchange on arbitrary external core states, via a common analytic germ up to the angular distance. Local totality by positive frequencies and triangular translations. No strong commutation claim.

[P4-SMEAR](#p4-smear) · [P4-WARD](#p4-ward) · [P4-OPE](#p4-ope) · [P4-JET](#p4-jet) · [P4-MOBIUS](#p4-mobius) · [P4-PROJECT](#p4-project) · [P4-testfield](glossary.md#p4-testfield) · [P4-radial](glossary.md#p4-radial)

## P4-WINDOW

**Proposed** · [Does all-genus positive sewing control a field on the entire input energy window?](proofs/phase-04/energy.md)

Repeated squaring of normalized punctured cylinders, two near-tangent doubles and compact remainders. Uniform polynomial window exponent given by the field dimension, without a prior input-energy estimate.

[P4-CLOSED](#p4-closed) · [P4-SEW](#p4-sew) · [P4-CIRCLE](#p4-circle) · [P4-FIELD](#p4-field) · [P4-OPE](#p4-ope) · [P4-MOBIUS](#p4-mobius) · [P4-PROJECT](#p4-project) · [P4-SMEAR](#p4-smear) · [P4-JET](#p4-jet) · [P4-NECK](#p4-neck) · [P4-radial](glossary.md#p4-radial) · [P4-testfield](glossary.md#p4-testfield) · [P4-expansion](glossary.md#p4-expansion)

## P8-BLOCK

**Proposed** · [Do the supplied-theory qubit regulators work at growing replica orders?](proofs/phase-08/regulator.md)

A three-cut construction from boundary sewing with fixed widths. Whole-edge reflected doubles give a linear active site budget in log inverse hole radius, sharp for the prescribed raw square law. Uniform exponential-in-degree bias bound on tiled graphs and torus grids.

[P1-BLOCK](#p1-block) · [P1-GRID](#p1-grid) · [P1-HOLES](#p1-holes) · [P1-LIFT](#p1-lift) · [P8-TILE](#p8-tile) · [P8-RATIO](#p8-ratio) · [P8-CAL](#p8-cal) · [P3-TORUS](#p3-torus) · [circle](glossary.md#circle) · [P1-exterior](glossary.md#p1-exterior) · [P1-cycle](glossary.md#p1-cycle) · [P4-representation](glossary.md#p4-representation) · [P8-squareDiagram](glossary.md#p8-squarediagram) · [replica](glossary.md#replica)

## P4-GRAPH

**Proposed** · [Can the unmarked amplitudes test a field-generated local realization?](proofs/phase-04/graphs.md)

Necessary and sufficient limiting scalar test for the net generated by the specified smeared closures. If passed, gives translation covariance, locality, cyclicity and simple-vacuum irreducibility. Strong locality is an additional condition.

[P4-SMEAR](#p4-smear) · [P4-WEAK](#p4-weak) · [P4-MOBIUS](#p4-mobius) · [P6-NET](#p6-net) · [P4-testfield](glossary.md#p4-testfield) · [P4-local](glossary.md#p4-local)

## P8-PRODUCT

**Proposed** · [What finite three-arc experiment certifies all joint levels, product tensors and conformal generators below a cutoff?](proofs/phase-08/products.md)

Common graded basis, exact spin multiplicities, geometric operator products and modes with error and resource bounds. Conditional on physical readout and gap data. Explicit asymptotics in the supplied fixed-width boundary construction.

[P8-CIRCLE](#p8-circle) · [P8-TILE](#p8-tile) · [P8-CHART](#p8-chart) · [P8-RATIO](#p8-ratio) · [P8-BLOCK](#p8-block) · [P8-ORBIT](#p8-orbit) · [P8-DEG](#p8-deg) · [P8-SEW](#p8-sew) · [P8-WORD](#p8-word) · [P8-RAW](#p8-raw) · [P8-WIND](#p8-wind) · [P8-SEP](#p8-sep) · [P8-SPIN](#p8-spin) · [P1-LIFT](#p1-lift) · [P4-representation](glossary.md#p4-representation) · [P4-expansion](glossary.md#p4-expansion) · [P8-orbitBall](glossary.md#p8-orbitball) · [P8-readout](glossary.md#p8-readout) · [P8-squareDiagram](glossary.md#p8-squarediagram) · [circle](glossary.md#circle)

## P4-SECTORS

**Proposed** · [Which localized and defect sectors are identified by an equivalence of the recovered net?](proofs/phase-04/sectors.md)

Spatial equivalence on a fixed oriented patch transports intrinsic representations, endomorphisms, conjugate equations and exchange where defined. One-sided defects use a marked inclusion and specified restrictions.

[P4-GRAPH](#p4-graph) · [P6-COLLAR](#p6-collar) · [P4-PROJECTION](#p4-projection) · [P4-localized](glossary.md#p4-localized) · [P4-KLM](glossary.md#p4-klm)

## P4-MARK

**Proposed** · [Do the finite charged product tensors determine an entire generated inclusion?](proofs/phase-04/marked-extension.md)

Specified neutral category and transporters, full finite field spaces, neutral vacuum copy and generation (49). Reconstruct all mixed moments and the vacuum inclusion. Relative gauge is finite and connected dynamics are unique when supplied compatibly.

[P4-CHANNEL](#p4-channel) · [P4-SECTORS](#p4-sectors) · [P4-mixed](glossary.md#p4-mixed) · [P4-localized](glossary.md#p4-localized)

## P4-ANYONS

**Proposed** · [Which data connect the three-region theory to the supplied and direct lattice implications?](proofs/phase-04/anyons.md)

Conditional comparison on total families, local generators, time and the represented neutral projection. Separate L94 and PR1 inputs, common subsequences, oriented category and relative defects.

[P4-GRAPH](#p4-graph) · [P6-COLLAR](#p6-collar) · [P4-HEIGHT](#p4-height) · [P4-MARK](#p4-mark) · [P4-SECTORS](#p4-sectors) · [P4-CATEGORY](#p4-category) · [P4-INDEX](#p4-index) · [P4-expected](glossary.md#p4-expected) · [P4-L94](glossary.md#p4-l94) · [P6-PR1](glossary.md#p6-pr1) · [P4-PR8](glossary.md#p4-pr8) · [P4-PR9](glossary.md#p4-pr9)
