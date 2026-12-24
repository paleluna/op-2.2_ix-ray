// Optional real IX native fixture. Compile only with the candidate under
// actual xrGame target, and invoke ONLY after config/factory initialization.
// Uses detached F_entity_Create objects; does not register them with A-Life,
// create player/inventory objects, grant quests, modify saves, or run game here.
// This fixture has not been built/linked/executed with IX by the staging agent.
#include "StdAfx.h"
#include "xrServer_Objects.h"
#include "xrServer_Objects_ALife_Items.h"
#include "xrMessages.h"
#include "legacy_exo_fixture_bytes.h"
#include <cmath>
#include <cstring>

namespace op22_exo_cse_fixture
{
    template <size_t N>
    void packet_bytes(NET_Packet& packet, const unsigned char (&bytes)[N])
    {
        static_assert(N < NET_PacketSizeLimit);
        std::memcpy(packet.B.data, bytes, N);
        packet.B.count = static_cast<u32>(N);
    }

    bool qclose(float lhs, float rhs)
    {
        return std::fabs(lhs - rhs) <= (1.f / 255.f);
    }

    struct Detached
    {
        CSE_Abstract* object;
        explicit Detached(const char* section) : object(F_entity_Create(section))
        {
            R_ASSERT2(object != nullptr, "EXO CSE fixture factory failed");
        }
        ~Detached() { F_entity_Destroy(object); }
        CSE_ALifeItemExoOutfit* exo() const
        {
            auto* p = smart_cast<CSE_ALifeItemExoOutfit*>(object);
            R_ASSERT2(p != nullptr, "EXO CSE fixture wrong factory class");
            return p;
        }
    };

    // Build a detached, exact ordinary v135 fixture from our canonical
    // v136 writer by removing ONLY the newly added final fields. The
    // preceding actual inherited bytes, original IX upgrades, flags and
    // condition are untouched. This is not a real user-save import.
    void remove_v136_tail(NET_Packet& packet, u16 tail_bytes)
    {
        u16 msg_id = 0;
        packet.r_begin(msg_id);
        R_ASSERT2(msg_id == M_SPAWN, "legacy fixture marker");
        shared_str section, name;
        packet.r_stringZ(section);
        packet.r_stringZ(name);
        packet.r_advance(2 + 24 + 8); // game/RP, pos+angles, four u16
        const u16 flags = packet.r_u16();
        R_ASSERT2((flags & M_SPAWN_FLAG_A) != 0, "legacy fixture branch");
        const u32 version_pos = packet.r_tell();
        R_ASSERT2(packet.r_u16() == 136, "legacy fixture current version");
        packet.r_advance(4); // game type and script version
        const u16 client = packet.r_u16();
        packet.r_advance(client + 2); // client data and m_tSpawnID
        const u32 size_pos = packet.r_tell();
        const u16 size = packet.r_u16();
        R_ASSERT2(size > tail_bytes + sizeof(u16) && size_pos + size == packet.B.count,
            "legacy fixture bounded state");
        const u16 legacy_version = 135;
        const u16 legacy_size = size - tail_bytes;
        std::memcpy(packet.B.data + version_pos, &legacy_version, sizeof(legacy_version));
        std::memcpy(packet.B.data + size_pos, &legacy_size, sizeof(legacy_size));
        packet.B.count -= tail_bytes;
    }

    // Call once from an explicitly enabled test-only native harness.
    void run()
    {
        Msg("OP22 EXO_CSE_NATIVE BEGIN");
        Detached ordinary("novice_outfit");
        R_ASSERT2(smart_cast<CSE_ALifeItemCustomOutfit*>(ordinary.object) != nullptr,
            "EXO fixture ordinary outfit class");
        R_ASSERT2(smart_cast<CSE_ALifeItemExoOutfit*>(ordinary.object) == nullptr,
            "ordinary outfit incorrectly becomes exo");

        Detached original("outfit_lethalspeed_exo_m2");
        auto* legacy = original.exo();
        NET_Packet old_state;
        packet_bytes(old_state, op22_old_exo_spawn);
        R_ASSERT2(legacy->Spawn_Read(old_state), "legacy EXO spawn-read failed");
        R_ASSERT2(legacy->m_wVersion == 118 && old_state.r_eof(),
            "old EXO STATE wrong version or cursor");
        R_ASSERT2(legacy->m_battery_section.size() == 0 && legacy->m_battery_charge == 0.f,
            "old original EXO has invented battery state");

        NET_Packet old_update;
        packet_bytes(old_update, op22_old_exo_update);
        u16 msg_id = 0xffff;
        old_update.r_begin(msg_id);
        R_ASSERT2(msg_id == M_UPDATE, "legacy EXO UPDATE marker mismatch");
        legacy->UPDATE_Read(old_update);
        R_ASSERT2(old_update.r_eof() && qclose(legacy->m_fCondition, 1.f)
            && legacy->m_battery_charge == 0.f,
            "old EXO UPDATE wrong cursor/base condition/charge");
        Msg("OP22 EXO_CSE_NATIVE V118 PASS");

        // Old IX ordinary item and pre-Exo generic equ_exo format: exact
        // earlier prefix and no new fields, never interpreted as battery.
        auto* ordinary_cse = dynamic_cast<CSE_ALifeItemCustomOutfit*>(ordinary.object);
        ordinary_cse->UseCurrentSpawnFormat();
        ordinary_cse->set_name_replace("op22_cse_mass_legacy_ordinary");
        ordinary_cse->m_fCondition = 0.42f;
        ordinary_cse->m_has_runtime_mass = true;
        ordinary_cse->m_fMass = 19.25f;
        NET_Packet prior_ordinary;
        ordinary_cse->Spawn_Write(prior_ordinary, true);
        remove_v136_tail(prior_ordinary, 5);
        Detached old_ordinary("novice_outfit");
        auto* old_item = dynamic_cast<CSE_ALifeItemCustomOutfit*>(old_ordinary.object);
        R_ASSERT2(old_item->Spawn_Read(prior_ordinary) && prior_ordinary.r_eof() &&
            old_item->m_wVersion == 135 && !old_item->m_has_runtime_mass &&
            std::fabs(old_item->m_fCondition - 0.42f) < 0.00001f &&
            old_item->m_fMass == pSettings->r_float("novice_outfit", "inv_weight"), "v135 ordinary read");
        Msg("OP22 EXO_CSE_NATIVE LEGACY135_ORDINARY PASS");

        Detached old_exo_source("exo_military_outfit"), old_exo_holder("exo_military_outfit");
        auto* old_exo_src = old_exo_source.exo();
        auto* old_exo = old_exo_holder.exo();
        old_exo_src->UseCurrentSpawnFormat();
        old_exo_src->set_name_replace("op22_cse_legacy_generic_exo");
        old_exo_src->m_u8NumItems = 0;
        NET_Packet legacy_generic;
        old_exo_src->Spawn_Write(legacy_generic, true);
        remove_v136_tail(legacy_generic, 7); // mass flag+f32, empty sz+q8
        R_ASSERT2(old_exo->Spawn_Read(legacy_generic) && legacy_generic.r_eof() &&
            old_exo->m_wVersion == 135 && old_exo->m_legacy_ix_no_battery && !old_exo->m_has_runtime_mass &&
            old_exo->m_battery_section.size() == 0 && old_exo->m_battery_charge == 0.f,
            "v135 generic Exo missing-tail legacy form");
        NET_Packet legacy_generic_up;
        legacy_generic_up.w_begin(M_UPDATE);
        old_exo_src->CSE_ALifeItemCustomOutfit::UPDATE_Write(legacy_generic_up);
        legacy_generic_up.r_begin(msg_id);
        old_exo->UPDATE_Read(legacy_generic_up);
        R_ASSERT2(legacy_generic_up.r_eof(), "v135 generic Exo UPDATE exact cursor");
        Msg("OP22 EXO_CSE_NATIVE LEGACY135_GENERIC_EXO PASS");

        // Real ordinary current v136 mass flag and full float survive; an
        // explicit zero is valid, not "missing". No actual world item.
        for (const float mass : {0.f, 19.25f, 10000.f})
        {
            ordinary_cse->m_has_runtime_mass = true;
            ordinary_cse->m_fMass = mass;
            NET_Packet packet;
            ordinary_cse->Spawn_Write(packet, true);
            R_ASSERT2(old_item->Spawn_Read(packet) && packet.r_eof() &&
                old_item->m_wVersion == 136 && old_item->m_has_runtime_mass && old_item->m_fMass == mass,
                "v136 ordinary persisted mass");
        }
        Msg("OP22 EXO_CSE_NATIVE CURRENT136_MASS PASS");

        // Match CALifeSimulatorBase::create old template -> current live clone.
        Detached clone("outfit_lethalspeed_exo_m2");
        NET_Packet clone_spawn;
        legacy->Spawn_Write(clone_spawn, true);
        R_ASSERT2(clone.exo()->Spawn_Read(clone_spawn) && clone_spawn.r_eof(),
            "EXO old template to current clone spawn cursor");
        R_ASSERT2(clone.exo()->m_wVersion == 136,
            "EXO clone current packet version changed");
        NET_Packet clone_up;
        clone_up.w_begin(M_UPDATE);
        legacy->UPDATE_Write(clone_up);
        clone_up.r_begin(msg_id);
        clone.exo()->UPDATE_Read(clone_up);
        R_ASSERT2(clone_up.r_eof() && clone.exo()->m_battery_section.size() == 0 &&
            clone.exo()->m_battery_charge == 0.f,
            "EXO old template to current UPDATE clone mismatch");
        Msg("OP22 EXO_CSE_NATIVE CLONE136 PASS");

        // Actual native CSE factory class, real base packet methods, no client.
        for (const float q : {0.f, 0.371f, 1.f})
        {
            Detached src_holder("exo_military_outfit");
            Detached dst_holder("exo_military_outfit");
            auto* src = src_holder.exo();
            auto* dst = dst_holder.exo();
            src->UseCurrentSpawnFormat();
            src->set_name_replace("op22_cse_fixture_detached");
            src->m_fCondition = 0.612f;
            src->m_has_runtime_mass = true;
            src->m_fMass = 19.25f;
            src->m_battery_section = "akkumulytor";
            src->m_battery_charge = q;
            src->m_u8NumItems = 0;

            NET_Packet base_state, state;
            base_state.w_begin(0);
            state.w_begin(0);
            src->CSE_ALifeItemCustomOutfit::STATE_Write(base_state);
            src->STATE_Write(state);
            R_ASSERT2(state.B.count == base_state.B.count + src->m_battery_section.size() + 2,
                "EXO STATE extra payload is not sz+q8");
            R_ASSERT2(std::memcmp(state.B.data, base_state.B.data, base_state.B.count) == 0,
                "EXO inherited state bytes changed");

            NET_Packet spawn;
            src->Spawn_Write(spawn, true);
            R_ASSERT2(dst->Spawn_Read(spawn) && spawn.r_eof()
                && dst->m_wVersion == 136 && dst->m_has_runtime_mass && dst->m_fMass == src->m_fMass
                && dst->m_battery_section == src->m_battery_section
                && qclose(dst->m_battery_charge, q)
                && std::fabs(dst->m_fCondition - src->m_fCondition) < 0.00001f,
                "EXO current STATE roundtrip mismatch");

            NET_Packet base_up, up;
            base_up.w_begin(M_UPDATE);
            up.w_begin(M_UPDATE);
            src->CSE_ALifeItemCustomOutfit::UPDATE_Write(base_up);
            src->UPDATE_Write(up);
            R_ASSERT2(up.B.count == base_up.B.count + 1
                && std::memcmp(up.B.data, base_up.B.data, base_up.B.count) == 0,
                "EXO UPDATE base prefix or size changed");
            up.r_begin(msg_id);
            R_ASSERT2(msg_id == M_UPDATE, "EXO UPDATE marker");
            dst->UPDATE_Read(up);
            R_ASSERT2(up.r_eof() && qclose(dst->m_fCondition, src->m_fCondition)
                && qclose(dst->m_battery_charge, q)
                && dst->m_battery_section == src->m_battery_section,
                "EXO current UPDATE condition/charge/cursor mismatch");
        }
        Msg("OP22 EXO_CSE_NATIVE CURRENT136 PASS");
        Msg("OP22 EXO_CSE_NATIVE PASS (detached packet fixtures only)");
    }
}
