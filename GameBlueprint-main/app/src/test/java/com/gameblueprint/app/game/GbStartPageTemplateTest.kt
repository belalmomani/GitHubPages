package com.gameblueprint.app.game

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/** صفحة البداية في قالب SUPER JORDAN: ابدأ اللعبة، المراحل، مخطط المراحل، الخريطة، خروج وما يلزمها. */
class GbStartPageTemplateTest {
    private val tpl = GbCatalog.template("super_jordan")!!
    private val start = GbStartPageTemplate.presets

    @Test fun startPageIsPartOfSuperJordanWithItsCategories() {
        assertTrue(tpl.presetItems.containsAll(start))
        val keys = tpl.categories.map { it.builtInKey }.toSet()
        for (k in GbStartPageTemplate.categoryKeys) assertTrue(k, k in keys)
        for (p in start) assertTrue(p.nameEn, p.categoryKey in keys)
        // لا قسم جديداً: كلها من الأقسام الجاهزة في الكتالوج.
        for (k in GbStartPageTemplate.categoryKeys) assertTrue(k, GbCatalog.categories.containsKey(k))
    }

    @Test fun theRequestedButtonsExistInArabicAndEnglish() {
        val buttons = start.filter { it.categoryKey == "ui_button" }
        for (ar in listOf("ابدأ اللعبة", "المراحل", "مخطط المراحل", "الخريطة", "خروج"))
            assertTrue(ar, buttons.any { it.nameAr.contains(ar) })
        for (en in listOf("Start Game", "Levels", "Level Planner", "Map", "Exit"))
            assertTrue(en, buttons.any { it.nameEn.startsWith(en) })
        assertTrue(start.any { it.categoryKey == "ui" && it.nameEn.startsWith("Main Menu Screen") })
        for (p in start) assertTrue(p.nameEn, p.nameAr.isNotBlank() && p.nameEn.isNotBlank() && p.descAr.isNotBlank() && p.descEn.isNotBlank())
    }

    @Test fun namesAreUniqueAndDoNotJoinRoleGroups() {
        val names = tpl.presetItems.map { it.nameEn }
        assertEquals(names.size, names.toSet().size)
        for (p in start) assertFalse(p.nameEn, p.nameEn.contains(GbGroups.SEP))
    }

    @Test fun builtInItemsHaveNoLinkAndOnlyTwoAudioNeedsAreExternal() {
        for (p in start.filter { it.sourceKind == GbSourceKind.BUILTIN }) assertTrue(p.nameEn, p.sourceUrl.isEmpty() && p.license.isEmpty())
        val ext = start.filter { it.sourceKind == GbSourceKind.EXTERNAL }
        assertEquals(2, ext.size)
        assertTrue(ext.all { it.categoryKey == "audio" && it.sourceUrl.isEmpty() && it.statusId == GbStatuses.NOT_SEARCHED })
    }

    @Test fun onlyTheAudioNeedsGoToGptAsMissing() {
        val p = GbOps.fromTemplate(tpl, "ا", "A")
        val missing = GbGaps.report(p).needLink.map { it.first.nameEn }
        assertTrue(missing.contains("Start Page Music Loop"))
        assertTrue(missing.contains("Button Click Sound"))
        for (n in start.filter { it.sourceKind == GbSourceKind.BUILTIN }.map { it.nameEn }) assertFalse(n, missing.contains(n))
    }

    @Test fun projectKeepsAllStartPageItems() {
        val p = GbOps.fromTemplate(tpl, "ا", "A")
        assertEquals(start.size, p.items.count { i -> start.any { it.nameEn == i.nameEn } })
    }
}
