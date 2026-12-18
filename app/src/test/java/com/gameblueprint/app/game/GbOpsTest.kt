package com.gameblueprint.app.game

import org.junit.Assert.*
import org.junit.Test

class GbOpsTest {
    private fun base(): GbProject = GbOps.fromTemplate(GbCatalog.template("blank")!!, "لعبة", "Game")

    @Test fun ensureCategoryCreatesOnceAndDetectsLanguage() {
        val (p1, c1) = GbOps.ensureCategory(base(), "المستشفيات")
        assertEquals("المستشفيات", c1.nameAr); assertEquals("", c1.nameEn)
        val (p2, c2) = GbOps.ensureCategory(p1, "المستشفيات")
        assertEquals(c1.id, c2.id); assertEquals(1, p2.categories.size)
        val (_, c3) = GbOps.ensureCategory(p2, "Hospitals")
        assertEquals("Hospitals", c3.nameEn)
    }

    @Test fun batchAddParsesBilingualLines() {
        val (p, c) = GbOps.ensureCategory(base(), "Streets")
        val r = GbOps.addItems(p, c.id, listOf("الشارع الرئيسي | Main Street", "", "الجسر", "Tunnel"))
        assertEquals(3, r.items.size)
        assertEquals("Main Street", r.items[0].nameEn); assertEquals("الشارع الرئيسي", r.items[0].nameAr)
        assertEquals("الجسر", r.items[1].nameAr); assertEquals("Tunnel", r.items[2].nameEn)
    }

    @Test fun deleteCategoryProtectsItems() {
        val (p, c) = GbOps.ensureCategory(base(), "A")
        val (p2, d) = GbOps.ensureCategory(p, "B")
        val p3 = GbOps.addItems(p2, c.id, listOf("x"))
        assertNull(GbOps.deleteCategory(p3, c.id, null))
        val moved = GbOps.deleteCategory(p3, c.id, d.id)!!
        assertEquals(1, moved.itemsOf(d.id).size); assertNull(moved.category(c.id))
    }

    @Test fun removingFieldKeepsStoredValues() {
        val p0 = GbOps.fromTemplate(GbCatalog.template("racing")!!, "", "R")
        val cat = p0.categories.first { it.builtInKey == "vehicle" }
        val p1 = GbOps.addItems(p0, cat.id, listOf("Car"))
        val item = p1.items[0].copy(values = mapOf("maxSpeed" to "200"))
        val p2 = GbOps.updateItem(p1, item)
        val p3 = GbOps.removeField(p2, cat.id, "maxSpeed")
        assertEquals("200", p3.items[0].values["maxSpeed"])
        assertTrue(p3.category(cat.id)!!.fields.none { it.key == "maxSpeed" })
    }

    @Test fun customStatusRemovalMovesItemsAndBuiltInsStay() {
        val (p, c) = GbOps.ensureCategory(base(), "A")
        val st = GbStatus(GbOps.newStatusId(), "مخصص", "Custom")
        var q = GbOps.addStatus(p, st)
        q = GbOps.addItems(q, c.id, listOf("i"))
        q = GbOps.updateItem(q, q.items[0].copy(statusId = st.id))
        q = GbOps.removeStatus(q, st.id, GbStatuses.NOT_SEARCHED)
        assertEquals(GbStatuses.NOT_SEARCHED, q.items[0].statusId)
        assertEquals(q, GbOps.removeStatus(q, GbStatuses.TESTED, GbStatuses.NOT_SEARCHED))
    }

    @Test fun templateCreatesNoItemsAndFreshIds() {
        val t = GbCatalog.template("open_world")!!
        val a = GbOps.fromTemplate(t, "a", ""); val b = GbOps.fromTemplate(t, "b", "")
        assertTrue(a.items.isEmpty()); assertEquals(t.categories.size, a.categories.size)
        assertTrue(a.categories.map { it.id }.intersect(b.categories.map { it.id }.toSet()).isEmpty())
    }

    @Test fun libraryImportAssignsNewIds() {
        val (p, c) = GbOps.ensureCategory(base(), "Chars")
        val p1 = GbOps.addItems(p, c.id, listOf("Hero"))
        val entry = GbLibraryEntry("e", 0, p1.category(c.id)!!, p1.items)
        val target = GbOps.importLibraryEntry(base(), entry, true)
        assertEquals(1, target.items.size)
        assertNotEquals(p1.items[0].id, target.items[0].id)
        assertNotNull(target.category(target.items[0].categoryId))
    }

    @Test fun existingItemsAreNotDuplicatedAndMergeKeepsUserData() {
        val (p, c) = GbOps.ensureCategory(base(), "Cars")
        val p1 = GbOps.addItems(p, c.id, listOf("Taxi", "taxi", "Bus"))
        assertEquals(2, p1.items.size)
        val p2 = GbOps.addItems(p1, c.id, listOf("TAXI"))
        assertEquals(2, p2.items.size)
        val existing = p2.items.first { it.nameEn == "Taxi" }.copy(specs = "mine")
        val merged = GbOps.mergeInto(existing, GbOps.newItem(c.id, "", "Taxi").copy(specs = "ai", descEn = "yellow cab", modifications = "red"))
        assertEquals("mine", merged.specs); assertEquals("yellow cab", merged.descEn); assertEquals("red", merged.modifications)
    }

    @Test fun truckEscapeTemplateStartsWithReadyLinks() {
        val t = GbCatalog.template("truck_escape")!!
        val a = GbOps.fromTemplate(t, "a", ""); val b = GbOps.fromTemplate(t, "b", "")
        assertTrue(t.presetItems.isNotEmpty())
        assertEquals(t.presetItems.size, a.items.size)
        assertTrue(a.items.all { i -> a.category(i.categoryId) != null })
        assertTrue(a.items.any { it.sourceUrl.startsWith("https://") && it.statusId == GbStatuses.FOUND })
        assertTrue(a.items.all { it.sourceUrl.isEmpty() || it.sourceUrl.startsWith("https://") })
        assertTrue(a.items.map { it.id }.intersect(b.items.map { it.id }.toSet()).isEmpty())
    }

    @Test fun truckEscapeHasVehicleDesignPartsAndStandards() {
        val p = GbOps.fromTemplate(GbCatalog.template("truck_escape")!!, "a", "")
        val keys = p.categories.map { it.builtInKey }.toSet()
        assertTrue(keys.containsAll(setOf("vehicle_design", "vehicle_part", "model_standards")))
        val parts = p.categories.first { it.builtInKey == "vehicle_part" }
        assertTrue(p.itemsOf(parts.id).size >= 8)
        val design = p.categories.first { it.builtInKey == "vehicle_design" }
        assertEquals(6, design.fields.count { it.key.startsWith("view") })
        assertEquals(9, design.fields.count { it.key.startsWith("chk") })
    }

    @Test fun truckEscapeHasEnvironmentStagesAndCharacters() {
        val p = GbOps.fromTemplate(GbCatalog.template("truck_escape")!!, "a", "")
        val keys = p.categories.map { it.builtInKey }.toSet()
        assertTrue(keys.containsAll(setOf("environment_design", "road_design", "environment_assets", "stage_design", "lighting_weather", "character")))
        val obstacle = p.categories.first { it.builtInKey == "obstacle" }
        assertTrue(obstacle.fields.any { it.key == "classification" })
        val stages = p.categories.first { it.builtInKey == "stage_design" }
        // 5 مراحل أصلية + 5 مراحل أضافها قالب خريطة العالم (GbWorldMapTemplate) إلى «تصميم المراحل».
        assertEquals(10, p.itemsOf(stages.id).size)
        assertTrue(p.itemsOf(stages.id).any { it.nameEn == "Stage 1: Desert Escape" })
        assertTrue(p.itemsOf(stages.id).any { it.nameEn == "Stage 5: City Escape" })
        assertTrue(p.itemsOf(stages.id).any { it.nameEn == "Tutorial Stage: Driving and Road Drawing" })
        val roads = p.categories.first { it.builtInKey == "road_design" }
        // 16 نوعاً سابقاً + 6 أشكال مسارات (منعطف واسع، يمين/يسار، تفرع، صاعد/هابط، مرتفع، صناعي) + 3 عناصر نظام الطريق المرسوم
        assertEquals(25, p.itemsOf(roads.id).size)
        val vfx = p.categories.first { it.builtInKey == "road_vfx" }
        assertTrue(p.itemsOf(vfx.id).size >= 10)
        assertTrue(p.items.any { it.sourceUrl == "https://opengameart.org/content/traffic-road-assets" && it.statusId == GbStatuses.FOUND })
        val chars = p.categories.first { it.builtInKey == "character" }
        assertTrue(p.itemsOf(chars.id).any { it.sourceUrl == "https://poly.pizza/m/Btfn3G5Xv4" && it.statusId == GbStatuses.FOUND })
    }

    @Test fun truckEscapeHasTiresDamageAndCustomization() {
        val p = GbOps.fromTemplate(GbCatalog.template("truck_escape")!!, "a", "")
        val keys = p.categories.map { it.builtInKey }.toSet()
        assertTrue(keys.containsAll(setOf("tire_set", "damage_state", "vehicle_customization")))
        val tires = p.categories.first { it.builtInKey == "tire_set" }
        assertEquals(6, p.itemsOf(tires.id).size)
        val design = p.categories.first { it.builtInKey == "vehicle_design" }
        assertTrue(design.fields.any { it.key == "ageClass" } && design.fields.any { it.key == "approved" })
        val vehicles = p.categories.first { it.builtInKey == "vehicle" }
        assertTrue(p.itemsOf(vehicles.id).any { it.sourceUrl == "https://poly.pizza/m/RUwMItmU4B" && it.statusId == GbStatuses.FOUND })
    }

    @Test fun truckEscapeHasRoadSystemCategories() {
        val p = GbOps.fromTemplate(GbCatalog.template("truck_escape")!!, "a", "")
        val keys = p.categories.map { it.builtInKey }.toSet()
        assertTrue(keys.containsAll(setOf("road_transition", "road_surface_detail", "road_marking")))
        val design = p.categories.first { it.builtInKey == "road_design" }
        assertTrue(design.fields.any { it.key == "drawnByPlayer" } && design.fields.any { it.key == "chkGodot43" })
        val roads = p.categories.first { it.builtInKey == "road" }
        assertTrue(p.itemsOf(roads.id).any { it.sourceUrl == "https://polyhaven.com/a/clean_asphalt" && it.statusId == GbStatuses.FOUND })
        val markings = p.categories.first { it.builtInKey == "road_marking" }
        assertEquals(6, p.itemsOf(markings.id).size)
    }
}
