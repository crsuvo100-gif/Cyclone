import pytest

from apps.cyclone.phase3.core_system import (
    CoreSystemImplementation,
    CoreSystemManagerImplementation,
)
from apps.cyclone.phase3.documentation_generator import DocumentationGeneratorImplementation
from apps.cyclone.phase3.feature_development import (
    FeatureDefinitionImplementation,
    FeatureTrackerImplementation,
    ImplementationPlanImplementation,
)


@pytest.mark.asyncio
async def test_phase3_feature_updates_are_mutable():
    feature = FeatureDefinitionImplementation(name="Example")
    tracker = FeatureTrackerImplementation()

    feature_id = await tracker.register_feature(feature)
    assert await tracker.update_feature(feature_id, {
        "name": "Updated",
        "status": "in_progress",
        "priority": 2,
        "details": {"owner": "cyclone"},
    })

    assert feature.feature_id == feature_id
    assert feature.name == "Updated"
    assert feature.status == "in_progress"
    assert feature.priority == 2
    assert feature.details == {"owner": "cyclone"}


def test_phase3_plan_serializes_timestamps():
    plan = ImplementationPlanImplementation(
        plan_id="PLAN-1",
        feature_id="FEAT-1",
        steps=[{"step_id": "STEP-1", "description": "Build"}],
    )

    restored = ImplementationPlanImplementation.from_dict(plan.to_dict())

    assert restored.plan_id == "PLAN-1"
    assert restored.created_at > 0
    assert restored.updated_at > 0


@pytest.mark.asyncio
async def test_phase3_core_system_create_and_readme_api():
    manager = CoreSystemManagerImplementation()
    system = await manager.create_system("Cyclone", {"version": "13.0"})

    assert isinstance(system, CoreSystemImplementation)
    assert system.system_id == "Cyclone"
    assert system.system_name == "Cyclone"
    assert system.status == "initial"
    assert manager.register_system(system) == "Cyclone"

    generator = DocumentationGeneratorImplementation()
    readme = generator.generate_readme({
        "name": "Cyclone",
        "version": "13.0",
    })
    assert readme.startswith("# Cyclone")
