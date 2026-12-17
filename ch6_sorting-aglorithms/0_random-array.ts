function input<T>(text: string, type: "string" | "number"): T {
  while (true) {
    const userInput: string | null = prompt(text);
    if (userInput) {
      switch (type) {
        case "number":
          if (Number.isInteger(parseInt(userInput))) return parseInt(userInput) as T;
          continue
        default:
          return userInput as T;
      }
    } else process.exit(0);
  }
}

const min: number = input<number>("Input minimum value", "number")
let max: number = input<number>("Input maximum value", "number")
while (max <= min) max = input<number>("Input maximum value", "number")
const n: number = input<number>("Input number of items", "number")
const filename: string = input<string>("Output filename", "string")

const arr: number[] = Array.from({ length: n }, (): number => min + Math.floor(Math.random() * (max - min + 1)))

console.log(`Generated array: ${arr}`);

Bun
  .file(filename)
  .write(`[${arr.toString()}]\n`)
  .catch(err => {
    if (err instanceof Error) {
      console.error(`An error occurred while writing array to disk.`);
      process.exit(-1)
    }
  })
  .finally(() => console.log(`Successfully saved array in ${filename}.`));
