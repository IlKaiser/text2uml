A group of economics students, inspired by Spotify's success, wants to build a music streaming website called Musicmatic. As they are unfamiliar with databases, they have asked you to design a UML class diagram. The requirements are as follows.

**Songs and Artists**
- Each **song** has a title, year, length, and genre.
- Each **artist** has a name, date of birth, and a URL linking to a website with more information (e.g., a Wikipedia page).
- An artist is uniquely identified by name.
- Every song belongs to exactly one artist.
- Song titles need not be unique; a song is uniquely identified only by the combination of its title and artist.

**Users**
- Each **user** has a unique ID, a name, and an address.
- There are two types of users:
  - **Regular users**, who buy music.
  - **Business users**, who upload (deliver) music. A business user additionally has a VAT number.
- A single person may act as a regular user at some times (e.g., when buying songs) and as a business user at other times (e.g., when uploading self-made songs).

**Uploading and Buying**
- Business users upload individual songs, each classified as either a **single** or a **hit**.
- Regular users can buy singles directly.
- Regular users can compose an **album** from multiple hits (singles cannot be included). For each hit in an album, its position is stored as a track number.
- An album created by a regular user can be turned into a suggestion for other regular users with similar purchasing behavior.
