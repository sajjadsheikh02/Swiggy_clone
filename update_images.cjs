const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

// 1. copy
const srcDir = path.join(__dirname, 'restuarants', 'photos');
const destDir = path.join(__dirname, 'public', 'photos');

try {
  if (!fs.existsSync(destDir)) fs.mkdirSync(destDir, { recursive: true });
  execSync(`powershell -Command "Copy-Item -Path '${srcDir}\\*' -Destination '${destDir}' -Recurse -Force"`);
} catch(e) { console.error("Copy failed", e); }

// 2. lookup map
const restaurants = fs.readdirSync(srcDir);
const imageMap = {};

for (const rest of restaurants) {
  const restPath = path.join(srcDir, rest);
  if (fs.statSync(restPath).isDirectory()) {
    imageMap[rest.toLowerCase()] = {};
    const files = fs.readdirSync(restPath);
    for (const file of files) {
      const ext = path.extname(file);
      const name = path.basename(file, ext);
      imageMap[rest.toLowerCase()][name.toLowerCase().trim()] = `/photos/${rest}/${file}`;
    }
  }
}

// 3. update mockData
const mockDataPath = path.join(__dirname, 'src', 'mockData.ts');
let tsContent = fs.readFileSync(mockDataPath, 'utf8');

// Extract just the array part
let jsonStart = tsContent.indexOf('[');
let jsonEnd = tsContent.lastIndexOf(']') + 1;
let arrayStr = tsContent.substring(jsonStart, jsonEnd);

// To parse it safely, we can write a small regex or eval it.
let data;
eval('data = ' + arrayStr);

// Mutate data
let matchCount = 0;
for (let r of data) {
    let rName = r.name.toLowerCase().trim();
    if (imageMap[rName]) {
        for (let m of r.menu) {
            let mName = m.name.toLowerCase().trim();
            if (imageMap[rName][mName]) {
                m.image = imageMap[rName][mName];
                matchCount++;
            }
        }
    }
}

console.log("Matched images:", matchCount);

// Serialize back
let newArrayStr = JSON.stringify(data, null, 2);
// Optionally remove quotes from keys to look like standard TS
newArrayStr = newArrayStr.replace(/"(\w+)":/g, "$1:");

let newTsContent = tsContent.substring(0, jsonStart) + newArrayStr + tsContent.substring(jsonEnd);

fs.writeFileSync(mockDataPath, newTsContent, 'utf8');
console.log("Done");
