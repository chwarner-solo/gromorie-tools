# api/src/grimoire/graphql/schema.py

from datetime import datetime
from typing import Optional, List
import strawberry
from enum import Enum


# ============================================================================
# ENUMS
# ============================================================================

@strawberry.enum
class AllegianceType(Enum):
    IMMUTABLE = "IMMUTABLE"
    CONDITIONAL = "CONDITIONAL"
    COVER = "COVER"


@strawberry.enum
class AllegianceStatus(Enum):
    ACTIVE = "ACTIVE"
    DORMANT = "DORMANT"
    SEVERED = "SEVERED"


@strawberry.enum
class QuestState(Enum):
    AVAILABLE = "AVAILABLE"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    ABANDONED = "ABANDONED"


@strawberry.enum
class NPCStatus(Enum):
    ALIVE = "ALIVE"
    MISSING = "MISSING"
    DEAD = "DEAD"


@strawberry.enum
class NodeType(Enum):
    PRIMARY_SPINE = "PRIMARY_SPINE"
    FACTION_ARC = "FACTION_ARC"
    CHARACTER_ARC = "CHARACTER_ARC"
    LARGER_STORY = "LARGER_STORY"


# ============================================================================
# TYPES
# ============================================================================

@strawberry.type
class Condition:
    id: str
    description: str


@strawberry.type
class SpineNode:
    id: str
    description: str
    node_type: NodeType
    next_gate_id: Optional[str] = None
    previous_gate_id: Optional[str] = None
    entry_condition_ids: List[str]
    exit_condition_ids: List[str]


@strawberry.type
class Faction:
    id: str
    name: str
    core_motivation: str
    description: str
    edicts: List[str]
    anathemas: List[str]
    party_standing: int = 0


@strawberry.type
class NPC:
    id: str
    name: str
    description: str
    status: NPCStatus = NPCStatus.ALIVE
    current_location_id: Optional[str] = None
    primary_faction_id: Optional[str] = None


@strawberry.type
class Location:
    id: str
    name: str
    description: str
    controlled_by_faction_id: Optional[str] = None
    resources: List[str]


@strawberry.type
class StoryArc:
    id: str
    name: str
    description: str
    state: QuestState = QuestState.AVAILABLE
    location_id: str
    parent_arc_id: Optional[str] = None
    involves_faction_ids: List[str]
    involves_npc_ids: List[str]
    teaches_party_knowledge: List[str]


@strawberry.type
class PlayerCharacter:
    id: str
    name: str
    backstory: str
    motivations_in_story: str
    deity_anathemas: List[str]
    deity_edicts: List[str]
    personal_anathemas: List[str]
    personal_edicts: List[str]


@strawberry.type
class Story:
    id: str
    name: str
    description: str
    created_at: datetime
    updated_at: datetime
    current_spine_node_id: str
    factions: List[Faction]
    npcs: List[NPC]
    locations: List[Location]
    player_characters: List[PlayerCharacter]
    story_arcs: List[StoryArc]


# ============================================================================
# INPUT TYPES
# ============================================================================

@strawberry.input
class CreateSpineNodeInput:
    description: str
    node_type: NodeType
    entry_condition_ids: Optional[List[str]] = None
    exit_condition_ids: Optional[List[str]] = None


@strawberry.input
class CreateStoryInput:
    name: str
    description: str
    spine_nodes: List[CreateSpineNodeInput]


@strawberry.input
class CreateFactionInput:
    name: str
    core_motivation: str
    description: str
    edicts: List[str]
    anathemas: List[str]


@strawberry.input
class CreateNPCInput:
    name: str
    description: str
    current_location_id: Optional[str] = None
    primary_faction_id: Optional[str] = None


@strawberry.input
class CreateQuestInput:
    name: str
    description: str
    location_id: str
    involves_faction_ids: Optional[List[str]] = None
    involves_npc_ids: Optional[List[str]] = None
    teaches_party_knowledge: Optional[List[str]] = None


# ============================================================================
# QUERIES
# ============================================================================

@strawberry.type
class Query:
    @strawberry.field
    def stories(self) -> List[Story]:
        """List all stories"""
        # TODO: Implement with Neo4j
        return []

    @strawberry.field
    def story(self, id: str) -> Optional[Story]:
        """Get a single story by ID"""
        # TODO: Implement with Neo4j
        return None

    @strawberry.field
    def story_quests(self, story_id: str, state: Optional[QuestState] = None) -> List[StoryArc]:
        """Get quests for a story, optionally filtered by state"""
        # TODO: Implement with Neo4j
        return []

    @strawberry.field
    def story_npcs(self, story_id: str) -> List[NPC]:
        """Get NPCs for a story"""
        # TODO: Implement with Neo4j
        return []

    @strawberry.field
    def story_factions(self, story_id: str) -> List[Faction]:
        """Get factions for a story"""
        # TODO: Implement with Neo4j
        return []


# ============================================================================
# MUTATIONS
# ============================================================================

@strawberry.type
class Mutation:
    @strawberry.mutation
    def create_story(self, input: CreateStoryInput) -> Story:
        """Create a new story with spine gates"""
        # TODO: Implement with Neo4j
        raise NotImplementedError("create_story not yet implemented")

    @strawberry.mutation
    def create_faction(self, story_id: str, input: CreateFactionInput) -> Faction:
        """Create a new faction in a story"""
        # TODO: Implement with Neo4j
        raise NotImplementedError("create_faction not yet implemented")

    @strawberry.mutation
    def create_npc(self, story_id: str, input: CreateNPCInput) -> NPC:
        """Create a new NPC in a story"""
        # TODO: Implement with Neo4j
        raise NotImplementedError("create_npc not yet implemented")

    @strawberry.mutation
    def create_quest(self, story_id: str, input: CreateQuestInput) -> StoryArc:
        """Create a new quest/story arc"""
        # TODO: Implement with Neo4j
        raise NotImplementedError("create_quest not yet implemented")


# ============================================================================
# SCHEMA
# ============================================================================

schema = strawberry.Schema(query=Query, mutation=Mutation)