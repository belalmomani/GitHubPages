package com.gameblueprint.app.game

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class GbSuperJordanTemplateTest {
    private val tpl = GbCatalog.template("super_jordan")!!

    @Test fun fourVerifiedKitsAreCc0() {
        val kits = GbSuperJordanTemplate.presets.take(4)
        assertEquals(4, kits.size)
        for (p in kits) {
            assertTrue(p.nameEn, p.sourceUrl.startsWith("https://") && p.sourceUrl.substringAfter("//").substringAfter("/").isNotEmpty())
            assertEquals(p.nameEn, "CC0", p.license)
        }
    }

    @Test fun noDownloadOrMirrorLinksAndUniqueUrls() {
        // نسخ CodeLove وسيطة (ظاهرة في الملاحظات) وقد يخدم النموذج نفسه دورين، فتُستثنى من فحص التكرار.
        val urls = tpl.presetItems.map { it.sourceUrl }.filter { it.isNotBlank() && !it.contains("codelove") }
        assertEquals(urls.size, urls.toSet().size)
        for (u in urls) assertTrue(u, !u.contains("/download/"))
    }

    @Test fun everyLicenseIsVisibleAndCustomOnesAreNeverAutoApproved() {
        for (p in tpl.presetItems) {
            // عناصر صفحة البداية تُبنى داخل Godot (بلا رابط) فلا ترخيص لها؛ الفحص لما له رابط.
            if (p.sourceUrl.isBlank()) continue
            assertTrue(p.nameEn, p.license.isNotBlank())
            if (GbLicense.check(p.license) == GbLicenseVerdict.BLOCKED) assertTrue(p.nameEn, p.notes.contains("مدفوع"))
            if (!GbLicense.isUsable(p.license)) assertTrue(p.nameEn, p.notes.contains("ترخيص") || p.notes.contains("خاص"))
            if (p.license == "CC-BY") assertTrue(p.nameEn, p.notes.contains("ذكر"))
        }
    }

    @Test fun marrowAndKinemiqShowTheirTermsButAreNotApproved() {
        for (name in listOf("Marrow Library", "Marrow Ready Characters", "Marrow Free Auto Rigger", "KinemIQ Fighting Library")) {
            val m = tpl.presetItems.first { it.nameEn.contains(name) }
            assertTrue(name, m.license.isNotBlank()); assertTrue(name, !GbLicense.isUsable(m.license))
        }
        assertTrue(tpl.presetItems.first { it.nameEn.contains("Marrow Library") }.sourceUrl.startsWith("https://marrowrig.com/"))
        val free = tpl.presetItems.first { it.nameEn.contains("KinemIQ Free 35") }
        assertEquals("CC0", free.license); assertTrue(free.sourceUrl.startsWith("https://github.com/Kinemiq/"))
    }

    @Test fun licenseLabelsAreReadable() {
        assertTrue(GbLicense.label("CC0", true).startsWith("مقبول"))
        assertTrue(GbLicense.label("CC-BY", false).contains("attribution"))
        assertTrue(GbLicense.label("", false).contains("No license"))
        assertTrue(GbLicense.label("Marrow Terms of Use (custom): commercial games allowed", false).contains("Not auto-approved"))
    }

    @Test fun everyPresetCategoryIsInTheTemplate() {
        val keys = tpl.categories.map { it.builtInKey }.toSet()
        for (p in tpl.presetItems) assertTrue(p.nameEn, p.categoryKey in keys)
        assertEquals(11, tpl.categories.size)
    }

    @Test fun projectIsBuiltFromIt() {
        val p = GbOps.fromTemplate(tpl, "ا", "A")
        assertEquals(tpl.presetItems.size, p.items.size)
        assertEquals(tpl.presetItems.count { it.sourceUrl.isNotBlank() }, p.items.count { it.sourceUrl.isNotBlank() })
    }

    @Test fun alternativesAreGroupedByRole() {
        val p = GbOps.fromTemplate(tpl, "ا", "A")
        val groups = GbGroups.groups(p).associateBy { it.role }
        assertTrue(groups.getValue("Hero").items.size >= 3)
        assertTrue(groups.getValue("Civilian Man").items.size >= 5)
        assertTrue(groups.getValue("Rigging Tool").items.size >= 3)
        assertEquals(6, groups.getValue("Civilian Woman").items.size)
        assertEquals(5, groups.getValue("Masks").items.size)
        assertTrue(groups.getValue("Combat Animations").items.size >= 8)
        val hero = p.items.first { it.nameEn.startsWith("Hero :: Man in Business Suit") }
        val alts = GbGroups.alternativesOf(p, hero)
        assertTrue(alts.size >= 2 && alts.none { it.id == hero.id })
        assertEquals("Hero", GbGroups.role(hero.nameEn))
        assertTrue(!GbGroups.candidate(hero.nameEn).contains("::"))
    }

    @Test fun rankingPutsAcceptedLicensesAndChosenFirst() {
        val a = GbItem(id = "1", categoryId = "c", nameEn = "Hero :: A", sourceUrl = "https://x.y/z", license = "CC0")
        val b = GbItem(id = "2", categoryId = "c", nameEn = "Hero :: B", sourceUrl = "https://x.y/w", license = "Custom terms")
        val c = b.copy(id = "3", nameEn = "Hero :: C", statusId = GbStatuses.ADDED)
        assertEquals("A", GbGroups.candidate(GbGroups.sorted(listOf(b, a)).first().nameEn))
        assertEquals("C", GbGroups.candidate(GbGroups.sorted(listOf(a, b, c)).first().nameEn))
    }

    @Test fun assetLinksListsAlternativesAndOldTemplatesHaveNoGroups() {
        val p = GbOps.fromTemplate(tpl, "ا", "A")
        val md = GbExporter.assetLinks(p, GbExportLang.EN)
        assertTrue(md.contains("4) Alternatives for the same role"))
        assertTrue(md.contains("### Hero ("))
        assertTrue(md.contains("Not chosen yet."))
        for (other in GbCatalog.templates.filter { it.id != "super_jordan" }) {
            assertTrue(other.id, other.presetItems.none { it.nameEn.contains(GbGroups.SEP) })
        }
    }

    @Test fun codeLoveAndMesh2MotionAreUsableAndMirrorIsNoted() {
        val cl = tpl.presetItems.filter { it.sourceUrl.startsWith("https://models.codelove.in/") }
        assertEquals(10, cl.size)
        for (i in cl) assertTrue(i.nameEn, GbLicense.isUsable(i.license))
        for (i in cl.filter { it.sourceUrl.contains("q-animated-characters") }) assertTrue(i.nameEn, i.notes.contains("Quaternius"))
        assertEquals("MIT", cl.first { it.nameEn.startsWith("Guard ::") }.license)
        val m = tpl.presetItems.first { it.nameEn == "Rigging Tool :: Mesh2Motion" }
        assertEquals("CC0", m.license); assertTrue(GbLicense.isUsable(m.license))
        assertTrue(tpl.presetItems.none { it.nameEn.contains(" - ") && it.nameEn.split(" - ")[0] in setOf("Formal Staff", "Hero", "Guard") })
    }

    @Test fun heroBlendSwapAndMesh2MotionLibraryAreUsableAndHonest() {
        val h = tpl.presetItems.first { it.nameEn.startsWith("Hero :: Man In Suit") }
        assertEquals("CC0", h.license); assertTrue(GbLicense.isUsable(h.license)); assertTrue(h.notes.contains("ليس واقعياً"))
        val m = tpl.presetItems.first { it.nameEn == "Combat Animations :: Mesh2Motion Human Animation Library" }
        assertTrue(GbLicense.isUsable(m.license)); assertTrue(m.notes.contains("لا صد"))
        val rig = tpl.presetItems.first { it.nameEn == "Rigging Tool :: Mesh2Motion" }
        assertTrue(rig.notes.contains("غير مؤكد"))
    }

    @Test fun qualterniusAnimationLibraryAdmitsOnlyPartIsFree() {
        val u = tpl.presetItems.first { it.nameEn == "Combat Animations :: Quaternius Universal Animation Library" }
        assertTrue(GbLicense.isUsable(u.license)); assertTrue(u.notes.contains("مجاني")); assertTrue(u.sourceUrl.startsWith("https://quaternius.com/"))
    }

    @Test fun guardHasOneRiggedCandidateAndMitCountsAsCredit() {
        assertTrue(GbLicense.isUsable("MIT"))
        assertEquals(3, GbGroups.groups(GbOps.fromTemplate(tpl, "ا", "A")).first { it.role == "Guard" }.items.size)
    }

    @Test fun lastGptBatchIsAddedWithCreditsAndHonestNotes() {
        for (n in listOf("Hero :: The Character of an Office Worker (BELAZ, CC-BY)", "Guard :: Female Police Officer Fully Rigged (Sketchfab, CC-BY)", "Gang Body :: Gangster Rigged (PropShop, CC-BY)")) {
            val i = tpl.presetItems.first { it.nameEn == n }
            assertEquals(n, "CC-BY", i.license); assertTrue(n, i.notes.contains("ذكر")); assertTrue(n, i.notes.contains("CC BY"))
        }
        val e = tpl.presetItems.first { it.nameEn == "Rigging Tool :: Ekza Studio" }
        assertEquals("MIT", e.license); assertTrue(e.notes.contains("VRM")); assertTrue(e.specs.contains("Alpha"))
        val k = tpl.presetItems.first { it.nameEn.endsWith("KayKit Character Animations Legacy") }
        assertTrue(k.specs.contains("Dash Front") && k.specs.contains("Block"))
    }

    @Test fun universalBaseCharactersAreCc0AndSayTheyHaveNoSuit() {
        val u = tpl.presetItems.first { it.nameEn.contains("Universal Base Characters") }
        assertEquals("CC0", u.license); assertTrue(u.notes.contains("جزء من الحزمة")); assertTrue(u.nameEn.contains("no suit"))
    }

    @Test fun suitedRealisticCandidatesAreCcByWithCreditsAndHeavyOneIsFlagged() {
        val heavy = tpl.presetItems.first { it.nameEn.startsWith("Hero :: Male Character in Suit") }
        assertEquals("CC-BY", heavy.license); assertTrue(heavy.notes.contains("ذكر")); assertTrue(heavy.descEn.contains("heavy"))
        val light = tpl.presetItems.first { it.nameEn.startsWith("Hero :: Human in Suit or Uniform") }
        assertTrue(light.notes.contains("Mridule"))
        assertTrue(tpl.presetItems.first { it.nameEn.contains("Universal Base Characters") }.descEn.contains("two"))
    }

    @Test fun coverageCountsUsableCandidatesAndExportShowsShortRoles() {
        val p = GbOps.fromTemplate(tpl, "ا", "A")
        val cov = GbGroups.coverage(p).associateBy { it.role }
        assertTrue(cov.getValue("Hero").total >= 5)
        assertTrue(cov.getValue("Hero").usable <= cov.getValue("Hero").total)
        assertTrue(!cov.getValue("Guard").enough || cov.getValue("Guard").usable >= GbGroups.TARGET)
        assertEquals(cov.values.sortedBy { it.usable }.map { it.role }, GbGroups.coverage(p).map { it.role })
        val md = GbExporter.assetLinks(p, GbExportLang.EN)
        assertTrue(md.contains("Role coverage (target: 4 usable candidates per role)"))
        assertTrue(md.contains("SHORT"))
    }

    @Test fun coverageIgnoresBlockedAndLinklessCandidates() {
        val a = GbItem(id = "1", categoryId = "c", nameEn = "Hero :: A", sourceUrl = "https://x.y/a", license = "CC0")
        val b = GbItem(id = "2", categoryId = "c", nameEn = "Hero :: B", sourceUrl = "", license = "CC0")
        val c = GbItem(id = "3", categoryId = "c", nameEn = "Hero :: C", sourceUrl = "https://x.y/c", license = "Paid")
        val p = GbProject(id = "p", nameAr = "ا", nameEn = "A", items = listOf(a, b, c))
        val h = GbGroups.coverage(p).single()
        assertEquals(3, h.total); assertEquals(1, h.usable); assertTrue(!h.enough)
    }
}
