# DiamondGradeQA

Compare independent diamond color and clarity assessments in CSV data, identify discrepancies and invalid entries.

## Getting started
Python 3.10+; no third-party dependencies. From the repository directory:

```sh
python -m diamondgradeqa examples/demo.csv
python -m unittest discover -s tests -v
```

The included example is synthetic. Replace it locally with your own file.

## Limitations
Only compares labels supplied by the user; never assigns a grade or produces a gemological certificate. No affiliation with any grading laboratory. Use anonymous sample IDs only. Supports D–Z and the listed standard clarity categories; fancy colors and special grading systems are outside scope.

## ગુજરાતી
બે સ્વતંત્ર ગ્રેડિંગ રેકોર્ડ વચ્ચે Color અને Clarityનો તફાવત શોધે છે. કોઈ સત્તાવાર સર્ટિફિકેટ બનાવતું નથી.

## Contributions
Bug reports, test cases and documentation improvements are welcome. Please use
synthetic examples and never submit personal records, API keys, client data,
or confidential workplace material.

MIT License.
