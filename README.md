# Password Strength Analyzer

My first Python repo is a small terminal project I built to practice regular expressions, functions, and unit tests. I wanted to see why a password gets a particular score and what changes when you try a second version.

## Try it

With Python 3 installed, run this from the project folder:

```sh
python main.py
```

To compare two practice passwords:

```sh
python main.py --compare
```

The comparison shows both scores, which length and character checks changed, and any tips for the second password. Use made-up examples. The terminal normally hides what you type, and the script processes inputs locally without saving them.

## How I scored it

Length earns up to three points. Uppercase, lowercase, digits, and symbols each add one point. A short list of common passwords, repeated characters, and sequences such as four consecutive digits can lower the score. These rules give a rough learning exercise score.

## Tests

```sh
python -m unittest discover tests
```
