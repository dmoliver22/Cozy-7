import { fol, flood, head, set, text, note, pic, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: Mrs M. J. O'Connell, The Last Colonel of the Irish Brigade (1892), I pp. 122, 173-174, 239 and II pp. 327-339 (the lament in Irish, stanza IV pp. 329-330; the English is ours); Dictionary of Irish Biography, Ní Chonaill, Eibhlín Dhubh, and Ó Laoghaire, Art. Notes: research_notes/new-look/D, story 1.
// Not to say: she drank his blood (not in this text); he was an outlaw; Morris was convicted, or died of the wound; the five pounds as a fact ("the story goes"); she wrote it down.
const T = { size: 15, leading: 1.33, gap: 0, color: '#ffffff' }, V = { color: '#ffffff', leading: 1.16 }, SND = { size: 15, leading: 1.25, gap: 0, indent: false, hyphens: false, color: CREAM };      // the sounds are ours, rough, in the manner of the Galway Express on page 1; léim, capall: P. W. Joyce, 1910
export default [
  fol('Read the big lines aloud. The words in quotation marks are roughly how they sound.'),
  flood(10, 18, 312, 447, RED),
  head(['Her husband’s horse came home alone.'], 18, 22, 296, 30, { color: '#ffffff' }),
  set(['My steadfast friend,', 'I never believed you dead', 'till your horse came to me', 'with her reins to the ground,', 'and your heart’s blood on her cheek.'], 18, 51, 190, 62, 30, V),
  text(['This is the song that his wife, it is said, made over him. She was Eibhlín Dubh Ní Chonaill, and he was Art Ó Laoghaire. He was shot in County Cork on 4 May 1773. In the song she takes three leaps, and rides to find him.'], 206, 52, 108, 62, 1, { ...T, size: 17, indent: false }),
  pic('n11-leap1', 18, 116, 150, 16.9),
  set(['I gave one leap, quickly,'], 176, 117, 138, 14, 30, V), text(['“Huggas lame gu toppig”'], 176, 131, 138, 7, 1, SND),
  pic('n11-leap2', 18, 138, 226, 21.1),
  set(['the second leap to the gate,'], 18, 160.5, 170, 18, 40, V), text(['“un dorra lame', 'gu gatta”'], 252, 143, 62, 16, 1, SND),
  text(['“’guss un tree-oo lame er mu khoppul”'], 200, 173, 114, 7, 1, { ...SND, align: 'right' }), pic('n11-leap3', 18, 184, 296, 19.9),
  head(['the third leap', 'onto my horse.'], 18, 201, 296, 116, { color: '#ffffff', leading: 1.0 }),
  set(['… till I found you dead before me', 'beside a low little furze bush,', 'no pope, no bishop, no priest', 'to read the psalm over you,'], 18, 322, 150, 48, 27, V),
  set(['only an old, old, worn woman', 'who spread over you', 'the edge of her cloak.'], 174, 322, 140, 38, 27, V),
  text(['She was one of twenty-two children, from a proud house in Kerry. Art had been a captain in the Hungarian hussars. She married him against the will of her family. “Love will not know nor hear reason,” wrote her brother Daniel.',
    'Then Art fell out with a magistrate, Abraham Morris. The story goes that Morris offered him five pounds for his mare. Art was a Catholic, and the law let any Protestant buy a Catholic’s horse for about that price, whether he wished to sell or not. A soldier of Morris’s escort shot him.',
    'A coroner’s court found Morris guilty. In September another court let him go. Even in death Art was in trouble: he was refused a place in the churchyard, and lay for years in a field outside.',
    'She never wrote the song down, as far as anybody knows. Women learned it by heart. About 1800 one of them, Nora Ní Shíndile, who sang over the dead for a living, said it aloud to somebody with a pen. In 1890, a hundred and seventeen years after the shot, a tenant’s daughter still knew three more verses. In one of them the grief is like a lock on a trunk whose key has gone astray, “until the rust comes on the screw”.'], 18, 372, 296, 91, 3, T),
];
