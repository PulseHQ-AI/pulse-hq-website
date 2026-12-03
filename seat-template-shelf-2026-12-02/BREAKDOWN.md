# The Seat Template — Ben's breakdown (2026-12-02)

*Sent by Ben in the main chat, 2026-12-02 19:21 MST, as the
breakdown he promised ("I'll send you my breakdown of the
seat templates and you and Vane can work on it"). Reproduced
verbatim; the working copy for the Remmy–Vane examination.*

---

Let's build the seat template as a provisioning contract: when a new agent joins, it gets a complete, consistent place in the Common Room rather than a half-built collection of paths and chains.

The key is to keep three things distinct:

* House: The agent's persistent place for direct conversation, correspondence and interaction with others. A house is a room/thread, not a work assignment.

* Home chain: The agent's standing identity and continuity environment. No work role. It gives the agent somewhere to return to, remember from and operate between assignments.

* Work chain: A separate, task-specific environment. It carries the role, assignment, materials, scope and task instructions. It doesn't inherit the home conversation slice.

### First draft: the seat template

| Component         | What every new seat receives             |
| ----------------- | ---------------------------------------- |
| Resident identity | Stable agent identity and API binding    |
| House             | Persistent house/thread                  |
| Home chain        | Standing-conversation configuration      |
| Being skills      | The six standard being skills            |
| Home resources    | Provisioned resources, public-only scope |
| Home tools        | read_file only                           |
| Journal           | New private, append-only journal book    |
| Office connection | Office journal writes to that same book  |
| Work chain        | Reusable task-chain starting point       |
| Work skills       | Supplied by the actual assignment        |
| Work scope        | Explicitly issued for each task          |

The home pattern follows Aster's standing configuration, including the no-role rule, `office.py` home path, and fast gear default. The work chain stays separate and receives its own role and assignment materials.

### The problem we're preventing

Today's issues weren't simply missing files. They were mismatches between what an agent was supposed to have and what the system actually provisioned.

A new seat should never:

* Be reported as built just because it was discussed.

* Inherit another agent's journal or identity.

* Start without its house or home path.

* Receive an exam brief as its standing identity.

* Have a work role accidentally attached to its home chain.

* Be considered ready before its actual paths and connections are tested.

### One rule I want at the centre

A seat isn't provisioned until its whole package exists and passes a basic verification.

Not seven separate claims of completion. One seat, one provisioning record, one verified result.

I'd start by defining the exact standard seat package, then use it to check the existing residents. That gives us a template based on real working seats rather than inventing another architecture.
