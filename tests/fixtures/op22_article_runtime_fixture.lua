-- OP-2.2 article fixture. MUST be explicitly invoked on a disposable IX world.
-- Does not set infoportions, quest flags, spawn objects, save/load, start dialogue,
-- or synthesize gameplay input. It deliberately adds one benign encyclopedia entry.
local M={}
local article="story_06"       -- articles_wawka.xml: plain encyclopedia Stories entry
local base="stalker_story_1" -- same XML base text
local text1="ui_load_health" -- genuine existing static localization key in text/ui.xml
local text2="ui_load_terr"   -- genuine existing static localization key in text/ui.xml
local function eq(got, expected, label) assert(got==expected,label..": "..tostring(got).." != "..tostring(expected)) end
function M.verify(actor)
    assert(actor,"existing actor required")
    eq(actor:article_exist(article),true,"article remains present")
    eq(actor:get_article_text_priority(article,base),0,"XML base text order")
    eq(actor:get_article_text_priority(article,text1),1,"first dynamic text order")
    eq(actor:get_article_text_priority(article,text2),2,"second dynamic text order")
    if type(log)=="function" then log("[OP22_ARTICLE_FIXTURE] READBACK_PASS "..article.." base=0 text1=1 text2=2") end
    return true
end
function M.prepare(actor, confirmation)
    assert(confirmation=="DISPOSABLE_IX_WORLD","explicit disposable-world flag required; no production saves")
    assert(actor and not actor:is_talking(),"run outside dialogue")
    assert(not actor:article_exist(article),"fixture article already known; do not modify pre-existing data")
    actor:add_article(article)
    eq(actor:article_exist(article),true,"added actual XML article")
    eq(actor:get_article_text_priority(article,base),0,"base XML text inserted")
    actor:add_article_text(article,text1)
    actor:add_article_text(article,text2)
    return M.verify(actor)
end
function M.test_duplicate_text(actor, confirmation)
    assert(confirmation=="DISPOSABLE_IX_WORLD","explicit disposable-world flag required")
    M.verify(actor)
    actor:add_article_text(article,text1) -- original expected ERROR duplicate, separate from clean smoke test
    M.verify(actor)
    local text3="ui_load_save_time" -- choose another benign existing string
    actor:add_article_text(article,text3)
    eq(actor:get_article_text_priority(article,text3),3,"duplicate did not consume an order index")
    if type(log)=="function" then log("[OP22_ARTICLE_FIXTURE] DUPLICATE_PASS text3=3") end
    return true
end
return M
