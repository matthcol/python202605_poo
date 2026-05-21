
## Powershell
Autoriser les scripts powershell (poste de formation) :
```
Set-ExecutionPolicy -ExecutionPolicy Unrestricted -Scope CurrentUser
```

## Installation des dépendances
Gestionnaire de dépendances : pip, conda, mamba, ...
```
conda install jupyterlab
conda install pandas numpy matplotlib
conda install pytest
```

```
pip install jupyterlab
pip install pandas numpy matplotlib
```

## Types de données natifs
### Types simples
- str : texte
- int : entier
- float : nombre avec partie décimale et/ou exposant
- complex
- bool : True, False
- None

### Types Complexes
- list
- tuple
- set
- dict

## Python avec C/C++
https://realpython.com/python-bindings-overview/

## OS et Système de fichiers
Modules Python
- sys : arguments, variables environnements, infos
- pathlib : type Path => lister, création, suppression
- shutils : copie ou opération par lots sur les fichiers
