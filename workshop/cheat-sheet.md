# Workshop cheat sheet

Text-only companion transcribed from the participant-facing workshop PDF. The original PDF contains the full formatting.
## Page 1

````text

CLOUDGPU / ICAC 2026                                                                                     1 / 3



Hola and forward deployment
Sessions 1 and 2


Hola

  hola-coder --version
  hola-coder -i
  Chat: paste classroom_prompt.txt; keep chat open.
  Second terminal: python3 -m unittest -v


Research project
Question: local or cloud inference? A: stable/sensitive/local; B: bursty/cloud; C: evaluate cost, latency,
privacy; human review. All three sources are fictional.
Forward deployment
Discover -> map workflow -> choose simplest architecture -> scope tools -> integrate -> pilot -> measure.
Model: interpret and synthesize. Code: enforce allowed IDs and review. Human: verify claims.
Success checks
No fake citations, evidence supports claims, uncertainty explicit, no publish tool, measured time and
quality. Valid JSON is not necessarily true.




Quick reference / research edition                                                                           1

````

## Page 2

````text

CLOUDGPU / ICAC 2026                                                                                        2 / 3



Hola language and compiler
Session 3


Commands
  holacc version
  holacc doctor
  holacc check FILE.hl
  holacc run FILE.hl
  holacc agents FILE.hl
  holacc build FILE.hl -o program
  ./program --hola-agents


Ordinary code
  func main() {
      n := 3
      var x float = float(n)
      println(x)
  }


Agent interface
  agent Tutor {
      input { question string }
      output { answer string }
      task "Explain {{question}}"
      max_turns 5
  }


Rules
Types: int, float, bool, string, []T, struct. Composite literal has no space before {; else follows closing brace
on the same line. Model is external at runtime.




Quick reference / research edition                                                                              2

````

## Page 3

````text

CLOUDGPU / ICAC 2026                                                                                3 / 3



Tools, skills and delivery
Session 3


Key syntax
  skill evidence {
      instructions "Cite source A."
      tool source_a() = read "sources/A.txt"
  }
  // In an agent: skills [evidence]
  // External skill: skills ["research-policy"]
  // Agent tool: tool consult = agent Tutor
  // Ordinary code: Tutor{question: "Hello"}.run()


Debugging
  HOLACC_VERBOSE=1 ./researcher "Local or cloud?"
  python3 -m unittest test_research -v
  python3 integrate.py --fixture


Deployment
holacc build research_agent.hl -o researcher -O2; file researcher; ldd researcher. Compatible libraries,
source data and model access are needed. Exit 3 indicates agent failure in the documented CLI. Restrict
tools and isolate at OS level.
Important
Never publish without approval. A source ID check cannot prove factual support. Fixture output is
simulated. Rehearse Hola compilation on the actual target.




Quick reference / research edition                                                                         3
````
