# RIT-SLS-Cost-Calculator

Simple calculator for the cost of SLS printing parts at the RIT Atrium Makerspace

The calculator assumes that you are printing PA11 Nylon powder at 10 cents per gram, which as of October 2026 is correct.

## How to use

1) ``git clone https://git.mechanizedstars.org/skt3623/RIT-SLS-Cost-Calculator.git``
2) ``mkdir ./RIT-SLS-Cost-Calculator/stl && cd RIT-SLS-Cost-Calculator/``
3) Put STL files in ``RIT-SLS-Cost-Calculator/stl/``
4) ``pip install numpy-stl`` (or ``yay -S python-numpy-stl`` from the AUR)
5) ``python3 stl_calc.py``

## Troubleshooting

### Script can't find files
* Check that the ``/stl`` folder inside the project directory has been created and your stl files are there

### Your mesh is not closed correctly error
* Model probably isn't manifold. Use 3D Print toolkit inside of blender to make manifold and clean up file