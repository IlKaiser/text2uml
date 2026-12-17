## Classes
- TileO: one Game; no pause/save; find hiddentile
- Game: mode
- Designer: defines game, board layout, deck
- Player: 2–4; currentplayer starts P1,P2,P3,P4; wintile→wins; currentcard
- PlayingPiece: color
- Board
- Tile: color white→black; hasbeenvisited; sides right/left/top/bottom max1; normaltile; wintile
- ActionTile: location; turnsuntilactive/tunrsuntilactive→normaltile
- HiddenTile; startingtile; tileo
- ConnectionPiece: currentconnectionpieces; spareconnectionpieces(32)
- Die
- Deck: numberofactioncards=32
- ActionCard: rolldieactioncard, connecttilesactioncard, removeconnectionactioncard, teleportactioncard(arbitrary non-current tile), loseturnactioncard

## Relationships
- Designer designs Game, defines Board layout, Deck
- Designer places Tiles, connects via ConnectionPieces
- Designer indicates hiddentile, startingtile, actiontile locations
- Board has Tiles; Tile connected 4 sides max1 via ConnectionPiece
- Player has PlayingPiece; rolls Die; moves along connected Tiles
- Player lands Tile→color/hasbeenvisited; hiddentile→win/end; actiontile→take currentcard first ActionCard from Deck, follow instructions
- Deck contains 32 ActionCards
