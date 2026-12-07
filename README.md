# ICAC research agent workshop
Use a prepared x86_64 GNU/Linux environment and a configured tool-capable model. Sources A/B/C are fictional. Do not use real confidential data.

`python3 -m unittest -v` tests the evidence validator. `python3 integrate.py --fixture` runs an explicitly simulated integration. Neither command invokes a model.

`holacc check research_agent.hl`; `holacc agents research_agent.hl`; `holacc build research_agent.hl -o researcher`; `./researcher --hola-agents`; `HOLACC_VERBOSE=1 ./researcher "Local or cloud?"`; `python3 integrate.py "Local or cloud?"`.

Hola sources are adapted from the v0.1.0 workshop guide, not independently compiled here. Rehearse with the actual compiler. The agent needs source files as runtime data. The model proposes conclusions; a human checks claims against the sources. A valid source ID does not prove a claim.
