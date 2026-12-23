<div align="center">

<img src="assets/banner.svg" alt="js-surprises, by BOX² Studio" width="100%" />

**JavaScript doing strange things, why it does them, and what to write instead.**

</div>

30 surprises. Some are only funny, most cause real bugs. Each one has the reason in two sentences and a line that starts with **Do this**.

Guess the output before you look. **It is real:** what you see was printed by Node.js, and it is checked again on every change.


**Comparing**

- [[] == ![] is true](#---is-true)
- [NaN is not equal to itself](#nan-is-not-equal-to-itself)
- [null is not 0, but it is >= 0](#null-is-not-0-but-it-is--0)
- [3 > 2 > 1 is false](#3--2--1-is-false)
- [Two identical objects are not equal](#two-identical-objects-are-not-equal)
- [Empty arrays are true](#empty-arrays-are-true)

**Numbers**

- [0.1 + 0.2 is not 0.3](#01--02-is-not-03)
- [Big numbers lose their last digits](#big-numbers-lose-their-last-digits)
- [parseInt goes wrong inside map](#parseint-goes-wrong-inside-map)
- [Math.max() is smaller than Math.min()](#mathmax-is-smaller-than-mathmin)
- [The number that becomes a text](#the-number-that-becomes-a-text)
- [typeof NaN is "number"](#typeof-nan-is-number)

**Arrays and objects**

- [Sorting numbers gives nonsense](#sorting-numbers-gives-nonsense)
- [fill gives the same object everywhere](#fill-gives-the-same-object-everywhere)
- [Copying an object only copies the first level](#copying-an-object-only-copies-the-first-level)
- [const does not freeze anything](#const-does-not-freeze-anything)
- [Object keys change order](#object-keys-change-order)
- [Removing items while looping skips some](#removing-items-while-looping-skips-some)
- [typeof null is "object"](#typeof-null-is-object)

**Functions and time**

- [The loop that prints 3 three times](#the-loop-that-prints-3-three-times)
- [setTimeout 0 is not immediate](#settimeout-0-is-not-immediate)
- [this gets lost](#this-gets-lost)
- [The return that returns nothing](#the-return-that-returns-nothing)
- [await does nothing in forEach](#await-does-nothing-in-foreach)
- [A missing await hides the error](#a-missing-await-hides-the-error)
- [Months start at 0](#months-start-at-0)

**Text**

- [An emoji has a length of 2](#an-emoji-has-a-length-of-2)
- [replace only changes the first one](#replace-only-changes-the-first-one)
- [A regex that answers true, then false](#a-regex-that-answers-true-then-false)
- [You can write banana with nothing](#you-can-write-banana-with-nothing)

## Comparing

### [] == ![] is true

`![]` is `false`. Then `==` turns both sides into numbers: an empty array becomes `""`, then `0`, and `false` is `0` too. **Do this:** always use `===`, which never converts.

```js
console.log([] == ![]);
console.log([] === ![]);
```

```text
true
false
```

### NaN is not equal to itself

`NaN` means "this is not a number", and two failed calculations have no reason to be equal. **Do this:** use `Number.isNaN`.

```js
console.log(NaN === NaN);
console.log([NaN].indexOf(NaN), [NaN].includes(NaN));
console.log(Number.isNaN("abc" * 2));
```

```text
false
-1 true
true
```

### null is not 0, but it is >= 0

`>=` turns `null` into `0`. `==` does not: `null` is only `==` to `undefined`. **Do this:** check for `null` first.

```js
console.log(null == 0, null > 0, null >= 0);
console.log(null == undefined);
```

```text
false false true
true
```

### 3 > 2 > 1 is false

It is read from left to right: `3 > 2` is `true`, then `true > 1` compares `1 > 1`. **Do this:** write both comparisons.

```js
console.log(3 > 2 > 1);
console.log(3 > 2 && 2 > 1);
```

```text
false
true
```

### Two identical objects are not equal

`===` asks "is it the same object?", not "does it look the same?". **Do this:** compare the values you care about.

```js
const a = { id: 1 };
const b = { id: 1 };
console.log(a === b, a.id === b.id);
console.log([1, 2] === [1, 2]);
```

```text
false true
false
```

### Empty arrays are true

Only `false`, `0`, `-0`, `0n`, `""`, `null`, `undefined` and `NaN` count as false. **Do this:** test the length.

```js
const cart = [];
if (cart) console.log("this runs");
if (cart.length === 0) console.log("the cart is empty");
```

```text
this runs
the cart is empty
```

## Numbers

### 0.1 + 0.2 is not 0.3

Numbers are stored in base 2, where 0.1 never ends, like 1/3 in base 10. Nearly every language does this. **Do this:** count money in cents, and compare decimals with a small margin.

```js
console.log(0.1 + 0.2);
console.log(0.1 + 0.2 === 0.3);
console.log((10 + 20) / 100);
console.log(Math.abs(0.1 + 0.2 - 0.3) < Number.EPSILON);
```

```text
0.30000000000000004
false
0.3
true
```

### Big numbers lose their last digits

Whole numbers are exact up to 9,007,199,254,740,991. Discord and database ids are often bigger. **Do this:** keep ids as text, or use `BigInt`.

```js
console.log(9007199254740993);
console.log(Number.MAX_SAFE_INTEGER);
console.log(9007199254740993n + 1n);
```

```text
9007199254740992
9007199254740991
9007199254740994n
```

### parseInt goes wrong inside map

`map` also sends the position, and `parseInt` takes it for the number base. **Do this:** use `Number`.

```js
console.log(["10", "10", "10"].map(parseInt));
console.log(["10", "10", "10"].map(Number));
```

```text
[ 10, NaN, 2 ]
[ 10, 10, 10 ]
```

### Math.max() is smaller than Math.min()

With no argument, each one gives its starting point: the value any number would beat. **Do this:** handle the empty list yourself.

```js
console.log(Math.max(), Math.min());
const scores = [];
console.log(scores.length ? Math.max(...scores) : "no score yet");
```

```text
-Infinity Infinity
no score yet
```

### The number that becomes a text

`+` joins as soon as one side is a text, while `-` always calculates. **Do this:** convert what comes from a form with `Number()`.

```js
console.log("5" + 3, "5" - 3);
console.log(1 + 2 + "3", "1" + 2 + 3);
console.log(Number("5") + 3);
```

```text
53 2
33 123
8
```

### typeof NaN is "number"

"Not a number" is one of the possible values of the number type. **Do this:** use `Number.isFinite` to check a result.

```js
console.log(typeof NaN);
console.log(Number.isFinite(NaN), Number.isFinite(12), Number.isFinite(1 / 0));
```

```text
number
false true false
```

## Arrays and objects

### Sorting numbers gives nonsense

`sort` compares as text by default, and `"10"` comes before `"9"`. **Do this:** give it a comparison. `sort` also changes the array; `toSorted` does not.

```js
console.log([10, 9, 1, 100].sort());
console.log([10, 9, 1, 100].sort((a, b) => a - b));

const original = [3, 1, 2];
console.log(original.toSorted((a, b) => a - b), original);
```

```text
[ 1, 10, 100, 9 ]
[ 1, 9, 10, 100 ]
[ 1, 2, 3 ] [ 3, 1, 2 ]
```

### fill gives the same object everywhere

`fill` puts one single array in the three boxes. **Do this:** use `Array.from`, which makes a new one each time.

```js
const wrong = Array(3).fill([]);
wrong[0].push("x");
console.log(wrong);

const right = Array.from({ length: 3 }, () => []);
right[0].push("x");
console.log(right);
```

```text
[ [ 'x' ], [ 'x' ], [ 'x' ] ]
[ [ 'x' ], [], [] ]
```

### Copying an object only copies the first level

`{ ...user }` still shares what is inside. **Do this:** use `structuredClone` for a full copy.

```js
const user = { name: "Ada", address: { city: "London" } };
const copy = { ...user };
copy.address.city = "Paris";
console.log(user.address.city);

const full = structuredClone(user);
full.address.city = "Rome";
console.log(user.address.city);
```

```text
Paris
Paris
```

### const does not freeze anything

It only stops you from giving the name to something else. **Do this:** use `Object.freeze`, which works on the first level only.

```js
const list = [1];
list.push(2);
console.log(list);

const settings = Object.freeze({ volume: 5 });
settings.volume = 11; // ignored, or an error in strict mode
console.log(settings.volume);
```

```text
[ 1, 2 ]
5
```

### Object keys change order

Keys that look like whole numbers come first, sorted. The others keep the order you added them in. **Do this:** use a `Map` when the order matters.

```js
const scores = { ada: 1, 10: 2, 2: 3 };
console.log(Object.keys(scores));

const map = new Map([["ada", 1], [10, 2], [2, 3]]);
console.log([...map.keys()]);
```

```text
[ '2', '10', 'ada' ]
[ 'ada', 10, 2 ]
```

### Removing items while looping skips some

After a removal everything slides by one, and the loop steps over the next item. **Do this:** build a new array with `filter`.

```js
const numbers = [1, 2, 2, 3];
numbers.forEach((n, i) => {
  if (n === 2) numbers.splice(i, 1);
});
console.log(numbers);
console.log([1, 2, 2, 3].filter((n) => n !== 2));
```

```text
[ 1, 2, 3 ]
[ 1, 3 ]
```

### typeof null is "object"

A mistake from the first version of JavaScript. Fixing it would break too many websites. **Do this:** compare with `null` directly.

```js
console.log(typeof null, typeof [], typeof {});
console.log(Array.isArray([]), null === null);
```

```text
object object object
true true
```

## Functions and time

### The loop that prints 3 three times

`var` makes one variable for the whole loop, and it is already 3 when the functions run. **Do this:** use `let`, which makes a new one at each turn.

```js
for (var i = 0; i < 3; i++) setTimeout(() => console.log("var", i));
for (let j = 0; j < 3; j++) setTimeout(() => console.log("let", j));
```

```text
var 3
var 3
var 3
let 0
let 1
let 2
```

### setTimeout 0 is not immediate

The current code always finishes first, then promises, then timers. **Do this:** never count on `setTimeout` to be on time.

```js
setTimeout(() => console.log("3. timer"), 0);
Promise.resolve().then(() => console.log("2. promise"));
console.log("1. normal code");
```

```text
1. normal code
2. promise
3. timer
```

### this gets lost

`this` depends on how a function is called, not on where it is written. **Do this:** pass an arrow function that makes the call.

```js
const player = {
  name: "Ada",
  hello() {
    return this?.name ?? "nobody";
  },
};
const hello = player.hello;
console.log(player.hello(), hello());

const safe = () => player.hello();
console.log(safe());
```

```text
Ada nobody
Ada
```

### The return that returns nothing

JavaScript adds a `;` after a `return` that is alone on its line. **Do this:** open the bracket on the same line.

```js
function broken() {
  return
  { ok: true };
}
function fixed() {
  return {
    ok: true,
  };
}
console.log(broken(), fixed());
```

```text
undefined { ok: true }
```

### await does nothing in forEach

`forEach` does not wait for anybody. **Do this:** use `for...of`, or `Promise.all` to do everything at once.

```js
const wait = (ms) => new Promise((done) => setTimeout(done, ms));

async function main() {
  [1, 2].forEach(async (n) => {
    await wait(10);
    console.log("forEach", n);
  });
  console.log("forEach is already over");
  await wait(50);

  for (const n of [1, 2]) {
    await wait(10);
    console.log("for...of", n);
  }
  console.log("really over");
}
main();
```

```text
forEach is already over
forEach 1
forEach 2
for...of 1
for...of 2
really over
```

### A missing await hides the error

Without `await`, `catch` only sees a promise that has not failed yet. **Do this:** write `await` in front of what can fail, inside the `try`.

```js
const save = async () => {
  throw new Error("disk full");
};
process.on("unhandledRejection", (e) => console.log("nobody caught:", e.message));

async function main() {
  try {
    await save();
  } catch (e) {
    console.log("caught:", e.message);
  }
  try {
    save();
  } catch (e) {
    console.log("never printed");
  }
}
main();
```

```text
caught: disk full
nobody caught: disk full
```

### Months start at 0

In `new Date(year, month, day)`, 0 is January and 11 is December. Days start at 1. **Do this:** write dates as text, `"2026-12-25"`.

```js
console.log(new Date(2026, 1, 1).toDateString());
console.log(new Date(2026, 0, 31 + 1).toDateString()); // too many days: next month
console.log(new Date("2026-12-25T12:00").getMonth());
```

```text
Sun Feb 01 2026
Sun Feb 01 2026
11
```

## Text

### An emoji has a length of 2

`length` counts pieces of 16 bits, not characters. **Do this:** use `Intl.Segmenter` to count what people see.

```js
console.log("a".length, "😀".length, "👨‍👩‍👧".length);
console.log([..."👨‍👩‍👧"].length);

const segmenter = new Intl.Segmenter("en", { granularity: "grapheme" });
console.log([...segmenter.segment("👨‍👩‍👧")].length);
```

```text
1 2 8
5
1
```

### replace only changes the first one

**Do this:** use `replaceAll`.

```js
console.log("a-b-c".replace("-", "+"));
console.log("a-b-c".replaceAll("-", "+"));
```

```text
a+b-c
a+b+c
```

### A regex that answers true, then false

With the `g` flag, a regex remembers where it stopped and continues from there. **Do this:** drop the `g` when you use `test`.

```js
const digits = /\d/g;
console.log(digits.test("a1"), digits.test("a1"));

const simple = /\d/;
console.log(simple.test("a1"), simple.test("a1"));
```

```text
true false
true true
```

### You can write banana with nothing

`+"a"` tries to turn the letter into a number and gives `NaN`. This one is useless, but now you can explain it.

```js
console.log(("b" + "a" + +"a" + "a").toLowerCase());
```

```text
banana
```

## Add a surprise

JavaScript got you with something that is not here? [Tell us](https://github.com/Babouche06610/js-surprises/issues/new). Surprises live in `lessons/`, and `python3 build.py` runs them all and writes this page (it needs Node.js 20 or newer).

If one of them made you laugh or saved your evening, a star helps the next person find it.

---

**The BOX² Studio team:** Babouche (founder, lead developer) · killian.maro (co-lead developer) · slimecarlate (CMO) · SirMacFrog (designer) · lilayo (administrator)

Made by [BOX² Studio](https://github.com/Babouche06610). Also: [errors-explained](https://github.com/Babouche06610/errors-explained) · [Discord](https://discord.gg/krqDb83zG6) · [Support us](https://buymeacoffee.com/box2studio) · MIT license
