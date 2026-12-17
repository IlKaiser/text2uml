## Classes

- `TeamSportsScoutingSystem` — software; club employee users.
- `ClubEmployee` — club staff user; roles: head coach, director, scout, head scout.
- `HeadCoach` — designated-player-profile identification; first-scouting-result comparison; short-list decision participant.
- `Director` — official-offer maker.
- `Scout` — long-list player notation; scouting-assignment work; scouting-report submission.
- `HeadScout` — long-list evaluation; scouting-assignment setup for its team; first-scouting-result comparison; short-list decision participant; some later-round scouting; final signing recommendation.
- `DesignatedPlayerProfile` — future-signing profile; target positions; player attributes.
- `TargetPosition` — position code/name; examples: GK/goalkeeper, LB/left back, etc.
- `PlayerAttribute` — name; value.
- `Player` — scouting subject; long-list candidate; short-list candidate; official-offer target.
- `LongList` — noted players; apparent designated-profile matches; periodic evaluation source.
- `ScoutingAssignment` — specific-player investigation; head-scout setup; scout-team work item; completion-to-report trigger; first or later scouting round.
- `ScoutingReport` — player report; pros; cons; recommendation.
- `Recommendation` — report recommendation; examples: key player, first team player, reserve team player, prospective player, not a good signing.
- `FirstScoutingResult` — designated-player-profile result; comparison input.
- `ShortList` — selected players; later-scouting-round basis.
- `OfficialOffer` — director-made player offer.

## Relationships

- `TeamSportsScoutingSystem` to `ClubEmployee` (1 -> 1..*), it is used by them (roles: head coach, director, scouts, head scout).
- `HeadCoach` to `DesignatedPlayerProfile` (1 -> 0..*), it identifies them for future signings.
- `DesignatedPlayerProfile` to `TargetPosition` (1 -> 1..*), it has them for a player (examples: GK/goalkeeper, LB/left back, etc.).
- `DesignatedPlayerProfile` to `PlayerAttribute` (1 -> 1..*), it has them as other player attributes (name/value per item).
- `Scout` to `Player` (0..* -> 0..*), they may note them on `LongList` (any time; apparent designated-profile match).
- `LongList` to `Player` (1 -> 0..*), it contains them (apparent designated-profile matches).
- `HeadScout` to `LongList` (1 -> 1), it evaluates it periodically (scouting-assignment setup source).
- `HeadScout` to `Scout` (1 -> 1..*), they are its team for scouting assignments.
- `HeadScout` to `ScoutingAssignment` (1 -> 0..*), it sets them up for its team (specific-player investigation; later rounds include some by it).
- `Scout` to `ScoutingAssignment` (0..* -> 0..*), they work them (team assignments; report at completion).
- `ScoutingAssignment` to `Player` (0..* -> 1), it investigates one more thoroughly (specific player; short-listed player: several later rounds possible).
- `ScoutingAssignment` to `ScoutingReport` (1 completed -> 1), its completion triggers one report.
- `Scout` to `ScoutingReport` (1 -> 0..*), they submit them at assignment completion.
- `ScoutingReport` to `Player` (0..* -> 1), it is about them.
- `ScoutingReport` to `Recommendation` (1 -> 1), it has one of them plus pros and cons.
- `FirstScoutingResult` to `DesignatedPlayerProfile` (0..* -> 1), they are for it (comparison context).
- `HeadCoach` to `HeadScout` (1 -> 1), they compare first scouting results for a profile (joint short-list decision on players).
- `ShortList` to `Player` (1 -> 0..*), it contains them (source: joint decision; post-first-result comparison).
- `HeadScout` to `Player` (1 -> 0..*), it may finally recommend them for signing.
- `Director` to `OfficialOffer` (1 -> 0..*), it makes them (prerequisite: final head-scout signing recommendation for target player).
- `OfficialOffer` to `Player` (0..* -> 1), it is for them.
