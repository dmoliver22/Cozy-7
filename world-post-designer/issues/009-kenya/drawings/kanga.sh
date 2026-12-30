#!/bin/bash
# The nine strips of cloth: pattern, saying (modern spelling), English. After W. E. Taylor, African Aphorisms (1891) [page images], modern
# forms checked against the University of Illinois list (V6, 1.2). English: Taylor's own on 2, 6, 7, 10, 11, 13; ours, after his, on 4, 5, 12.
# Usage: bash kanga.sh <path to draw.sh>
k(){ PAT=$2 SAY="$3" ENG="$4" bash "$D" kanga.py $1 312 16; }
D="$1"
k p02_kanga chain "KINGA NA KINGA, NDIPO MOTO UWAKAPO" "Firebrand and firebrand, then it is the fire burns"
k p04_kanga hex "MGENI NAJE, MWENYEJI APONE" "Let the guest come, so that the host may get relief"
k p05_kanga ripple "MTOTO UMLEAVYO, NDIVYO AKUAVYO" "As you nurse a child, so the child will grow"
k p06_kanga line "KIMYA KINGI KINA MSHINDO MKUU" "Much silence has a mighty noise"
k p07_kanga lamps "WEMA HAUOZI" "Kindness decays not"
k p10_kanga ridge "KUPOTEA NJIA NDIKO KUJUA NJIA" "To lose the way, that is to know the way"
k p11_kanga papers "KWELI INGAWA UCHUNGU NIAMBIE, USINIFICHE" "The truth, even though it be bitter, tell it me and hide it not"
k p12_kanga rice "MAMBO MAARIFA, SI NGUVU" "Things are managed by knowing how, not by force"
k p13_kanga lanes "BAADA YA DHIKI, FARAJA" "After distress, solace"
