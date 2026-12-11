let min: number = -1;
let max: number = -1;
let n: number = -1;
let arr: number[] = [];

const promptMin: string = "Input minimum value: ";
const promptMax: string = "Input maximum value: ";
const promptN: string = "Input number of items: ";

process.stdout.write(promptMin);

for await (const line of console) {
  min = parseInt(line);
  if (min < 0) {
    process.stdout.write(promptMin);
  } else {
    break
  }
}

process.stdout.write(promptMax);

for await (const line of console) {
  max = parseInt(line);
  if (max < min) {
    process.stdout.write(promptMax);
  } else {
    break
  }
}

process.stdout.write(promptN);

for await (const line of console) {
  n = parseInt(line);
  if (n < 1) {
    process.stdout.write(promptN);
  } else {
    break;
  }
}

for (let i: number = 0; i < n; i++) {
  arr.push(min + Math.floor(Math.random() * (max - min + 1)));
}

console.log(`Generated array: ${arr}`);
Bun
  .file("array.txt")
  .write(`[${arr.toString()}]\n`)
  .catch(err => {
    if (err instanceof Error) console.error(`An error occurred while writing array to disk.`);
  })
  .finally(() => console.log("Successfully saved array in array.txt."));
