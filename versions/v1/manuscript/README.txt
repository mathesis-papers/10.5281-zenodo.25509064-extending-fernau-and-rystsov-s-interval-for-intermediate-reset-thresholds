Extending Fernau and Rystsov's interval for intermediate reset thresholds to restricted alphabets
Haobo Ma and Wenlin Zhang, 20 December 2026. CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0, or run pdflatex note.tex twice
with a current TeX Live distribution. The bibliography is in note.tex.

Theorem 1 and Corollary 2 have written proofs. The two linked Lean files
cover two-factor attainment with the hypotheses stated in the note.
Run python3 check.py with Python 3.9 or newer and assertions enabled.
Each output row lists the factor count, alphabet size, threshold cap,
number of instances and number of matrices. All nonempty allowed sets
and all ordered threshold tuples between zero and the cap are included.
The program compares exhaustive cover and matching costs with shortest
resets obtained by breadth-first search over tuples of state images
for every admissible chain matrix. The first nine rows use one to three
factors and letters with cap two. The last repeats the binary two-factor
case up to cap five.
