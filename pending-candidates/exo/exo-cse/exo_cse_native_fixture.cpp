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

        // Match CALifeSimulatorBase::create old template -> current live clone.
        Detached clone("outfit_lethalspeed_exo_m2");
        NET_Packet clone_spawn;
        legacy->Spawn_Write(clone_spawn, true);
        R_ASSERT2(clone.exo()->Spawn_Read(clone_spawn) && clone_spawn.r_eof(),
            "EXO old template to current clone spawn cursor");
        R_ASSERT2(clone.exo()->m_wVersion == 135,
            "EXO clone current packet version changed");
        NET_Packet clone_up;
        clone_up.w_begin(M_UPDATE);
        legacy->UPDATE_Write(clone_up);
        clone_up.r_begin(msg_id);
        clone.exo()->UPDATE_Read(clone_up);
        R_ASSERT2(clone_up.r_eof() && clone.exo()->m_battery_section.size() == 0 &&
            clone.exo()->m_battery_charge == 0.f,
            "EXO old template to current UPDATE clone mismatch");
        Msg("OP22 EXO_CSE_NATIVE CLONE135 PASS");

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
                && dst->m_wVersion == 135 && dst->m_battery_section == src->m_battery_section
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
        Msg("OP22 EXO_CSE_NATIVE CURRENT135 PASS");
        Msg("OP22 EXO_CSE_NATIVE PASS (detached packet fixtures only)");
    }
}
