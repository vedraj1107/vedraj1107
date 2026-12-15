# Artwork

`README.md` and `assets/` are generated. Do not edit them by hand.

Edit the artwork or wording in `theme/tools/make_src.py`, then:

```
pip install fonttools uharfbuzz
python3 theme/tools/make_src.py     # redraws theme/src/*.svg
python3 theme/build.py              # rebuilds README.md + assets/
```
