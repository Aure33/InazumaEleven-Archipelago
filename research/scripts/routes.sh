# Raccourcis de trajet pour avancer dans l'histoire (BizHawk de recherche, télécommande).
#   source research/scripts/routes.sh ; i02_to_gate ; gate_to_b04 ; b04_to_club
# Coordonnées tirées des scripts de carte (map_boxes.py) ; une sortie ne se déclenche qu'en y entrant à pied.
cd "$(dirname "${BASH_SOURCE[0]}")" || return
P=../.venv/bin/python
R() { timeout 110 python3 remote.py "$@" >/dev/null; }
st() { $P play.py state; }
adv() { timeout 115 $P play.py adv "$@"; }
i02_to_gate() { timeout 60 $P play.py exit mr01i01 >/dev/null; python3 where.py goto 18538 50000 512 >/dev/null; R "press Down 90" "wait 150"; }
gate_to_b04() { python3 where.py goto -98000 -81920 2048 >/dev/null; R "press Left 200" "wait 150"; }
b04_to_club() { python3 where.py goto 32360 -76000 1080 >/dev/null; R "press Up 30" "press A 10" "wait 200"; }
club_to_b04() { python3 where.py goto 10240 11000 858 >/dev/null; R "press Down 60" "wait 200"; }
b04_to_gate() { python3 where.py goto 90000 -53817 1080 >/dev/null; R "press Right 200" "wait 150"; }
town() { timeout 60 $P play.py town "$@" >/dev/null; }
# Parler aux personnages n… jusqu'à ce que StoryFlag change (captures t_<n>).
talkall() {
    local f n s
    f=$($P play.py state | sed 's/.*StoryFlag \([0-9]*\).*/\1/')
    for n in "$@"; do
        timeout 60 $P play.py talk "$n" >/dev/null 2>&1
        s=$(adv 12 "t_$n"); echo "$n $s"
        case "$s" in *"StoryFlag $f "*) ;; *) break;; esac
    done
}
# Porte principale (mr01b01/51/52) → carte de la ville → Commerces → galerie → entrepôt → hangar secret (mr02i10).
gate_to_hangar() {
    town 200 100
    python3 where.py goto 149504 -41488 856 >/dev/null; R "press Up 90" "wait 150"
    python3 where.py goto 79217 83587 568 >/dev/null; R "press Right 90" "wait 150"
    python3 where.py goto 79090 8000 1136 >/dev/null; R "press Up 40" "press A 10" "wait 200"
}
