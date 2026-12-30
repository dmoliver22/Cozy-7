// Pictures that wait for a photograph. have('p01-maathai') is true once the processed file is in images/; until then the page prints its drawn standby.
import fs from 'node:fs';
export const have = (name) => fs.existsSync(new URL(`./images/${name}.jpg`, import.meta.url));
