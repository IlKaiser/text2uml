Classes
Player — attributes, profiles, lists
Employee — roles (Head Coach, Director, Scout)
Designated Player Profile — target positions, player attributes
Target Position — type (GK, LB, etc.)
Player Attribute — name, value
Scouting Assignment — investigation task
Scouting Report — pros, cons, recommendation
Long List — players matching a profile
Short List — selected players
Official Offer — action

Relationships
Employee -> Designated Player Profile (1 -> 0..*) identifying profiles for signings
Designated Player Profile -> Target Position (1 -> 1..*) and Player Attribute (1 -> 0..*)
Scout -> Long List (1 -> 0..*) noting players matching a profile at any time
Long List <-> Scouting Assignment (1 -> 0..*), evaluated by the Head Scout
Scouting Report -> Player (1 -> 1) submitted after an Assignment completion
Scout -> Scouting Report (1 -> 0..*) submitting reports about its player
Long List -> Short List (1 -> 0..*) decided upon by the Head Coach and Head Scout comparison
Short List <-> Scouting Assignment (1 -> 0..*), carried out for each short-listed player
Player -> Official Offer (1 -> 0..*) when recommended by the head scout, which the Director makes
