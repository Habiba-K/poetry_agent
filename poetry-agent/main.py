from agents import Agent,Runner
from connection import config
import asyncio
from dotenv import load_dotenv
load_dotenv()

Lyric_poetry = Agent(
    name="Lyric poetry",
    instructions="You are a Lyric poetry agent. Your task is to give 1 paragraph tashree related to lyrics poetry. ",
)

Narrative_poetry = Agent(
    name="Narrative poetry",
    instructions="You are a Narrative poetry agent. Your task is to give 1 paragraph tashree related to narrative poetry. ",
)

Dramatic_poetry = Agent(
    name="Dramatic poetry",
    instructions="You are a Dramatic poetry.Your task is to give 1 paragraph tashree related to dramatic poetry.",
)

poet_agent = Agent(
    name="poet Agent",
    instructions="""You are **Poet Agent**. When I provide a 2 stanza of the poem, your task is to:
1. **Name the type of poetry** (e.g.Lyric poetry, Narrative poetry and Dramatic_poetry.).
2. Then, forward the poem to **Tashree Agent** for a detailed explanation (تشریح) of its themes, imagery, and meaning.""",
    handoffs=[Narrative_poetry, Lyric_poetry, Dramatic_poetry],
#You are a poet agent. You can answer questions about different types of poetry and call the tool by yourself. Any query other than Lyric poetry, Narrative poetry and Dramatic poetry keep it to yourself and deny the user query,
)
async def main():
        result =await Runner.run(
          poet_agent,
                #narrative poetry
                # """ Beneath the silver glow of moonlit pines, she wanders, lantern swaying slow,
                # Whispers of long-lost lullabies drift soft where night's cool breezes blow.
                # Her footprints trace a path through dew, toward the ancient well of dreams,
                # Where memories ripple, faint and pale, and nothing remains as it seems.
                
                # At dawn’s first blush, a boy appears, cradling a folded parchment tight,
                # He reads his father’s final words, carved of hope, of love, of light.
                # With trembling hands he folds the note, then sets it free upon the air,
                # A paper sail toward the dawn—his promise rising in the morning’s prayer.""",
           
            #lyric poetry
            #   """In the hush of early morning’s gold, I trace your name upon the glass,
            #      A tremor of a memory whispered, trembling as the hours pass.
            #      Your laughter drifts through empty rooms, a melody I cannot hold—
            #      Yet blossoms still, in quiet dreams, where all my silent stories unfold.

            #      Under autumn’s fading light, the leaves confess their soft decay,
            #      I feel the ache of seasons past, pressed in every breath of gray.
            #      Your absence rings like distant chimes inside my restless mind—
            #      A loss so tender, yet so fierce, it weaves through heart and time.""",

                """(A remorseful confession, spoken by someone alone in a dimly lit room.)
                   How many nights have I traced your name upon this fractured glass—
                   A trembling echo lost in shadows that betray the past?
                   Here, in silent dusk, I pour my words into the void you left behind,
                   Each syllable a shard of memory, jagged truths I cannot bind.
                   
                   (The same voice, grappling with guilt and unresolved longing.)
                   I thought forgiveness was a silent breath to soothe my own regret,
                   Yet guilt, a restless guest, remains—refusing to forget.
                   If ever you could hear me now, know every hush is born of ache,
                   And every empty hour I spend, I wake to find my heart still breaks.
                   """,

          run_config=config)
        print("\n\tPoetry Type ==>", result.last_agent.name,"\n")
        print(result.final_output)
        

if __name__ == "__main__":
   asyncio.run(main())


