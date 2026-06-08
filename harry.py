from logic import *

rain = Symbol("rain")  # it's raining
hagrid = Symbol("Hagrid")  # harry visisted hagrid
dumbledore = Symbol("Dumbledore")  # harry visited dumbledore
sentence = And(rain, hagrid)

knowledge = And(
    And(
        Implication(Not(rain), hagrid),
        Or(hagrid, dumbledore),
        Not(And(hagrid, dumbledore)),
        dumbledore,
    )
)

print(knowledge.formula())


print(model_check(knowledge=knowledge, query=rain))