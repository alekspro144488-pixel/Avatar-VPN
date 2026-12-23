import re
B='V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/'
def edit(f, pairs):
    s=open(B+f,encoding='utf-8').read()
    for a,b in pairs:
        s,n=re.subn(a,lambda m:b,s,count=1)
        assert n==1,(f,a)
    open(B+f,'w',encoding='utf-8').write(s)

T='compose/Theme.kt'
s=open(B+T,encoding='utf-8').read()
i=s.index('private val DarkColor'); j=s.index('// Semantic Colors')
block=s[i:j]
colors=dict(primary='5B9BFF',onPrimary='061230',primaryContainer='1C3566',onPrimaryContainer='CFE0FF',
 secondary='5B9BFF',onSecondary='061230',secondaryContainer='1C3566',onSecondaryContainer='CFE0FF',
 background='080E1F',onBackground='EAF0FF',surface='080E1F',onSurface='EAF0FF',onSurfaceVariant='8A9BC4',
 outlineVariant='22345C',surfaceContainerLowest='050A17',surfaceContainerLow='0D1530',
 surfaceContainer='101A38',surfaceContainerHigh='142042',surfaceContainerHighest='1A2950')
for k,v in colors.items():
    block=re.sub(r'(\b%s = Color\(0xFF)\w{6}'%k, lambda m:m.group(1)+v, block)
open(B+T,'w',encoding='utf-8').write(s[:i]+block+s[j:])
edit(T,[(r'darkTheme: Boolean = resolveDarkTheme\(\)','darkTheme: Boolean = true'),
 (r'dynamicColor && Build','false && Build'),
 (r'colorConfigType = Color\(0xFF\w{6}\)','colorConfigType = Color(0xFF5B9BFF)'),
 (r'colorFabActive = Color\(0xFF\w{6}\)','colorFabActive = Color(0xFF5B9BFF)')])

M='main/component/MainScreen.kt'
edit(M,[
 (r'var showDelAllConfirm by','var tab by rememberSaveable { mutableIntStateOf(0) }\n    var showDelAllConfirm by'),
 (r'topBar = \{\s*MainTopBar\(','topBar = {\n                if (tab != 1) AvatarTitle { onAction(MainAction.UpdateSubscriptions) } else MainTopBar('),
 (r'floatingActionButton = \{\},','bottomBar = { Column { if (tab == 1) AvatarAdd(onAction); AvatarNav(tab) { tab = it } } },'),
 (r'if \(groups\.isNotEmpty\(\)\) \{\s*Column\(','if (tab != 2 && groups.isNotEmpty()) {\n                    Column('),
 (r'end = innerPadding\.calculateEndPadding\(layoutDirection\)\n','end = innerPadding.calculateEndPadding(layoutDirection),\n                                bottom = innerPadding.calculateBottomPadding()\n'),
 (r'if \(groups\.size > 1\) \{','if (tab == 0) AvatarPower(isRunning, displayText, onAction)\n                        if (groups.size > 1) {'),
 (r'(?s)MainBottomBar\(.*?it\.height \}\s*\)','if (tab == 2) AvatarSettings(onNavigate, Modifier.padding(innerPadding))'),
])

open(B+'main/component/AvatarUi.kt','w',encoding='utf-8').write('''package com.v2ray.ang.ui.mobile.main.component

import androidx.compose.foundation.*
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.ui.graphics.Color
import androidx.compose.material3.*
import androidx.compose.runtime.Composable
import androidx.compose.ui.*
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.v2ray.ang.ui.mobile.main.MainAction

@Composable
fun AvatarTitle(onRefresh: () -> Unit) {
    Row(Modifier.fillMaxWidth().statusBarsPadding().padding(horizontal = 20.dp, vertical = 8.dp),
        verticalAlignment = Alignment.CenterVertically) {
        Text("Avatar VPN", Modifier.weight(1f), color = MaterialTheme.colorScheme.primary,
            style = MaterialTheme.typography.headlineSmall, fontWeight = FontWeight.Bold)
        FilledTonalButton(onClick = onRefresh) { Text("⟳ Обновить") }
    }
}

@Composable
fun AvatarPower(isRunning: Boolean, status: String, onAction: (MainAction) -> Unit) {
    val c = MaterialTheme.colorScheme
    val mark = if (isRunning) c.primary else c.onSurfaceVariant
    Column(Modifier.fillMaxWidth().padding(12.dp), horizontalAlignment = Alignment.CenterHorizontally) {
        Box(Modifier.size(170.dp).clip(CircleShape).background(c.surfaceContainerHigh)
            .border(3.dp, if (isRunning) c.primary else c.outlineVariant, CircleShape)
            .clickable { onAction(MainAction.ToggleService) }, contentAlignment = Alignment.Center) {
            Canvas(Modifier.size(64.dp)) {
                val w = 7.dp.toPx()
                drawArc(mark, -55f, 290f, false, style = Stroke(w, cap = StrokeCap.Round))
                drawLine(mark, Offset(size.width / 2, -w), Offset(size.width / 2, size.height / 2), w, StrokeCap.Round)
            }
        }
        Text(status, Modifier.padding(top = 12.dp).clickable { onAction(MainAction.TestCurrentServer) },
            color = c.onSurfaceVariant)
    }
}

@Composable
fun AvatarNav(tab: Int, onSelect: (Int) -> Unit) {
    val c = MaterialTheme.colorScheme
    Row(Modifier.fillMaxWidth().navigationBarsPadding().padding(16.dp, 8.dp)
        .clip(CircleShape).background(c.surfaceContainer)
        .border(1.dp, c.outlineVariant, CircleShape).padding(6.dp)) {
        listOf("Главная" to "⌂", "Серверы" to "☰", "Настройки" to "⚙").forEachIndexed { i, item ->
            val on = tab == i
            val color = if (on) c.primary else c.onSurfaceVariant
            Column(Modifier.weight(1f).clip(CircleShape)
                .background(if (on) c.primaryContainer else c.surfaceContainer)
                .clickable { onSelect(i) }.padding(vertical = 8.dp),
                horizontalAlignment = Alignment.CenterHorizontally) {
                Text(item.second, color = color, style = MaterialTheme.typography.titleLarge)
                Text(item.first, color = color, style = MaterialTheme.typography.labelMedium)
            }
        }
    }
}

@Composable
fun AvatarAdd(onAction: (MainAction) -> Unit) {
    Row(Modifier.fillMaxWidth().padding(horizontal = 16.dp), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
        FilledTonalButton({ onAction(MainAction.ImportClipboard) }, Modifier.weight(1f).height(52.dp)) { Text("+ Вставить") }
        FilledTonalButton({ onAction(MainAction.ImportQRcode) }, Modifier.weight(1f).height(52.dp)) { Text("QR-код") }
    }
}

@OptIn(ExperimentalFoundationApi::class)
@Composable
internal fun AvatarServerCard(row: ServerRowUiModel, selected: Boolean, onClick: () -> Unit, onMore: () -> Unit) {
    val c = MaterialTheme.colorScheme
    val shape = RoundedCornerShape(20.dp)
    val first = row.remarks.takeIf { it.isNotEmpty() }?.codePointAt(0) ?: 0
    val hasFlag = first in 0x1F1E6..0x1F1FF && row.remarks.length >= 4
    val flag = if (hasFlag) row.remarks.take(4) else "🌐"
    val name = if (hasFlag) row.remarks.drop(4).trim() else row.remarks
    Row(Modifier.fillMaxWidth().padding(horizontal = 16.dp, vertical = 4.dp).clip(shape)
        .background(if (selected) c.primaryContainer else c.surfaceContainer)
        .border(1.dp, if (selected) c.primary else c.outlineVariant, shape)
        .combinedClickable(onClick = onClick, onLongClick = onMore).padding(12.dp),
        verticalAlignment = Alignment.CenterVertically) {
        Box(Modifier.size(46.dp).clip(RoundedCornerShape(14.dp)).background(c.surfaceContainerHighest),
            contentAlignment = Alignment.Center) { Text(flag, style = MaterialTheme.typography.titleLarge) }
        Column(Modifier.weight(1f).padding(horizontal = 12.dp)) {
            Text(name, fontWeight = FontWeight.Bold, maxLines = 1)
            Text(row.typeDescription.uppercase().replace(" / ", " · "), color = c.primary,
                style = MaterialTheme.typography.labelMedium, maxLines = 1)
        }
        val ms = row.testDelayMillis
        if (ms != 0L) Text(if (ms < 0) "n/a" else "● $ms ms", style = MaterialTheme.typography.labelLarge,
            color = if (ms < 0 || ms > 500) Color(0xFFFF5A67) else if (ms > 120) Color(0xFFF2C94C) else Color(0xFF4ADE80))
    }
}

@Composable
fun AvatarSettings(onNavigate: (MainDestination) -> Unit, modifier: Modifier = Modifier) {
    Column(modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(16.dp),
        verticalArrangement = Arrangement.spacedBy(8.dp)) {
        MainDestination.entries.forEach { d ->
            Card(onClick = { onNavigate(d) }, modifier = Modifier.fillMaxWidth()) {
                Row(Modifier.padding(16.dp), verticalAlignment = Alignment.CenterVertically) {
                    Icon(painterResource(d.iconRes), null, tint = MaterialTheme.colorScheme.primary)
                    Text(stringResource(d.labelRes), Modifier.padding(start = 16.dp))
                }
            }
        }
    }
}
''')
P='main/component/MainServerPager.kt'
edit(P,[(r'(?s)private fun ServerListItem\(.*?(?=internal suspend fun PagerState)','''private fun ServerListItem(
    row: ServerRowUiModel,
    isSelected: Boolean,
    doubleColumnDisplay: Boolean,
    actions: ServerRowActions
) {
    AvatarServerCard(row, isSelected, { actions.select(row.guid) }, { actions.more(row.guid, row.profile) })
}

'''),(r'\n +ItemDivider\(\)\n','\n')])
print('OK')

# своя иконка: файл icon.png в корне репозитория
import os, shutil
if os.path.exists('icon.png'):
    os.makedirs('V2rayNG/app/src/main/res/drawable-nodpi', exist_ok=True)
    shutil.copy('icon.png', 'V2rayNG/app/src/main/res/drawable-nodpi/avatar_icon.png')
    mf='V2rayNG/app/src/main/AndroidManifest.xml'
    m=open(mf,encoding='utf-8').read()
    m,n=re.subn(r'android:(icon|roundIcon)="@mipmap/ic_launcher[^"]*"', lambda x:'android:%s="@drawable/avatar_icon"'%x.group(1), m)
    assert n
    open(mf,'w',encoding='utf-8').write(m)
    print('icon OK')

# щит при подключении, карточка подписки, кнопки на главной
C='main/component/'
edit(C+'MainScreen.kt',[
 (r'if \(groups\.size > 1\) \{','AvatarProvider(groups.getOrNull(pagerState.currentPage)?.remarks ?: "", onAction)\n                        if (groups.size > 1) {'),
 (r'if \(tab == 1\) AvatarAdd','if (tab != 2) AvatarAdd'),
])
edit(C+'AvatarUi.kt',[
 (r'(?s)drawArc\(mark.*?StrokeCap\.Round\)\n            \}','''if (isRunning) {
                    val p = androidx.compose.ui.graphics.Path().apply {
                        moveTo(size.width * .5f, 0f)
                        lineTo(size.width * .92f, size.height * .18f)
                        lineTo(size.width * .92f, size.height * .52f)
                        quadraticTo(size.width * .86f, size.height * .84f, size.width * .5f, size.height)
                        quadraticTo(size.width * .14f, size.height * .84f, size.width * .08f, size.height * .52f)
                        lineTo(size.width * .08f, size.height * .18f)
                        close()
                    }
                    drawPath(p, mark, style = Stroke(w, cap = StrokeCap.Round, join = androidx.compose.ui.graphics.StrokeJoin.Round))
                } else {
                    drawArc(mark, -55f, 290f, false, style = Stroke(w, cap = StrokeCap.Round))
                    drawLine(mark, Offset(size.width / 2, -w), Offset(size.width / 2, size.height / 2), w, StrokeCap.Round)
                }
            }'''),
])
open(B+C+'AvatarUi.kt','a',encoding='utf-8').write('''
@Composable
fun AvatarProvider(name: String, onAction: (MainAction) -> Unit) {
    val c = MaterialTheme.colorScheme
    val shape = RoundedCornerShape(22.dp)
    Row(Modifier.fillMaxWidth().padding(horizontal = 16.dp, vertical = 6.dp).clip(shape)
        .background(c.surfaceContainer).border(1.dp, c.outlineVariant, shape).padding(14.dp, 8.dp),
        verticalAlignment = Alignment.CenterVertically) {
        Column(Modifier.weight(1f)) {
            Text("Подписка", color = c.onSurfaceVariant, style = MaterialTheme.typography.labelMedium)
            Text(name, fontWeight = FontWeight.Bold, maxLines = 1)
        }
        TextButton({ onAction(MainAction.UpdateSubscriptions) }) { Text("Обновить") }
        TextButton({ onAction(MainAction.TestRealAllServers) }) { Text("Пинг") }
    }
}
''')
print('extra OK')

# меню не выезжает свайпом, окно добавления подписки, звёздный фон
edit(C+'MainScreen.kt',[
 (r'drawerState = drawerState,\n        drawerContent','drawerState = drawerState,\n        gesturesEnabled = drawerState.isOpen,\n        drawerContent'),
 (r'Box\(Modifier\.fillMaxSize\(\)\) \{','Box(Modifier.fillMaxSize()) {\n                AvatarStars()'),
])
if os.path.exists('icon.png'):
    edit(C+'MainDrawer.kt' if os.path.exists(B+C+'MainDrawer.kt') else C+'MainDrawerContent.kt',[
     (r'R\.mipmap\.ic_launcher_foreground','R.drawable.avatar_icon'),
     (r'colorFilter = if','colorFilter = if (true) null else if')])
edit(C+'AvatarUi.kt',[(r'(?s)@Composable\nfun AvatarAdd\(.*?(?=@OptIn\(ExperimentalFoundationApi)','''@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun AvatarAdd(onAction: (MainAction) -> Unit) {
    var open by remember { mutableStateOf(false) }
    var link by remember { mutableStateOf("") }
    val shape = RoundedCornerShape(18.dp)
    val tall = Modifier.height(54.dp)
    Row(Modifier.fillMaxWidth().padding(horizontal = 16.dp), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
        Button({ open = true }, tall.weight(1f), shape = shape) { Text("+ Добавить") }
        FilledTonalButton({ onAction(MainAction.ImportClipboard) }, tall.weight(1f), shape = shape) { Text("Вставить") }
        FilledTonalButton({ onAction(MainAction.ImportQRcode) }, tall, shape = shape) { Text("QR") }
    }
    if (open) ModalBottomSheet(onDismissRequest = { open = false }) {
        Column(Modifier.fillMaxWidth().padding(20.dp, 0.dp, 20.dp, 24.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp)) {
            Text("Добавить подписку", style = MaterialTheme.typography.headlineSmall, fontWeight = FontWeight.Bold)
            OutlinedTextField(link, { link = it }, Modifier.fillMaxWidth(), singleLine = true,
                shape = shape, placeholder = { Text("Вставьте ссылку") })
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                FilledTonalButton({ open = false; onAction(MainAction.ImportClipboard) }, tall.weight(1f), shape = shape) { Text("Буфер") }
                FilledTonalButton({ open = false; onAction(MainAction.ImportConfigLocal) }, tall.weight(1f), shape = shape) { Text("Файл") }
                FilledTonalButton({ open = false; onAction(MainAction.ImportQRcode) }, tall.weight(1f), shape = shape) { Text("QR") }
            }
            Button({ onAction(MainAction.ImportBatchConfig(link.trim())); link = ""; open = false },
                tall.fillMaxWidth(), enabled = link.isNotBlank(), shape = shape) { Text("Добавить") }
            TextButton({ open = false }, Modifier.fillMaxWidth()) { Text("Отмена") }
        }
    }
}

''')])
s=open(B+C+'AvatarUi.kt',encoding='utf-8').read()
s=s.replace('import androidx.compose.runtime.Composable','import androidx.compose.runtime.*')
s+='''
@Composable
fun AvatarStars() {
    val color = MaterialTheme.colorScheme.primary
    Canvas(Modifier.fillMaxSize()) {
        repeat(60) { i ->
            val x = (i * 137 % 101) / 101f * size.width
            val y = (i * 89 % 97) / 97f * size.height
            drawCircle(color, (1 + i % 3).dp.toPx() * .6f, Offset(x, y), alpha = .15f + (i % 5) * .08f)
        }
    }
}
'''
open(B+C+'AvatarUi.kt','w',encoding='utf-8').write(s)
print('v3 OK')

# без пустой группы Default
edit('../../vm/MainViewModel.kt',[(r'result \+= MmkvManager\.decodeSubscriptions\(\)\n',
 'result += MmkvManager.decodeSubscriptions().filterNot {\n            it.guid == AppConfig.DEFAULT_SUBSCRIPTION_ID && MmkvManager.decodeServerList(it.guid).isEmpty()\n        }\n')])
edit(C+'MainScreen.kt',[
 (r'if \(tab != 2 && groups\.isNotEmpty\(\)\) \{','if (tab != 2) {'),
 (r'AvatarProvider\(groups','if (groups.isNotEmpty()) AvatarProvider(groups'),
])
print('v4 OK')
