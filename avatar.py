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

# v5: новая кнопка, панель, карточка подписки, настройки
U=B+C+'AvatarUi.kt'
drop=('AvatarTitle','AvatarPower','AvatarNav','AvatarSettings','AvatarProvider','AvatarStars')
parts=re.split(r'\n(?=@)', open(U,encoding='utf-8').read())
open(U,'w',encoding='utf-8').write('\n'.join(p for p in parts if not any('fun %s('%n in p for n in drop)))
pro='''package com.v2ray.ang.ui.mobile.main.component

import androidx.compose.animation.core.*
import androidx.compose.foundation.*
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.*
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.platform.LocalUriHandler
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.v2ray.ang.handler.MmkvManager
import com.v2ray.ang.ui.mobile.main.MainAction

private const val BOT = "https://t.me/VPNAvatar_bot"

@Composable
fun AvatarTitle(onRefresh: () -> Unit) {
    Row(Modifier.fillMaxWidth().statusBarsPadding().padding(horizontal = 20.dp, vertical = 8.dp),
        verticalAlignment = Alignment.CenterVertically) {
        //ICON
        Text("Avatar VPN", Modifier.weight(1f), color = MaterialTheme.colorScheme.primary,
            style = MaterialTheme.typography.headlineSmall, fontWeight = FontWeight.Bold)
        FilledTonalIconButton(onClick = onRefresh) { Text("⟳", style = MaterialTheme.typography.titleLarge) }
    }
}

@Composable
private fun rememberWave(): Float {
    val value by rememberInfiniteTransition(label = "pulse").animateFloat(
        initialValue = 0f, targetValue = 1f, animationSpec = infiniteRepeatable(tween(2200)), label = "wave")
    return value
}

@Composable
fun AvatarPower(isRunning: Boolean, status: String, selected: String?, onAction: (MainAction) -> Unit) {
    val c = MaterialTheme.colorScheme
    val wave = if (isRunning) rememberWave() else 0f
    val server = remember(selected) { selected?.let { MmkvManager.decodeServerConfig(it)?.remarks } }
    val mark = if (isRunning) Color.White else c.primary
    Column(Modifier.fillMaxWidth(), horizontalAlignment = Alignment.CenterHorizontally) {
        Box(Modifier.size(172.dp), contentAlignment = Alignment.Center) {
            Canvas(Modifier.fillMaxSize()) {
                val r = size.minDimension / 2
                drawCircle(Brush.radialGradient(listOf(c.primary.copy(alpha = if (isRunning) .7f else .25f), Color.Transparent)), r)
                if (isRunning) drawCircle(c.primary, r * (.72f + .28f * wave), alpha = 1f - wave, style = Stroke(2.dp.toPx()))
            }
            Box(Modifier.size(124.dp).clip(CircleShape)
                .background(Brush.verticalGradient(
                    if (isRunning) listOf(Color(0xFF4F9BFF), Color(0xFF1747C9))
                    else listOf(c.surfaceContainerHighest, c.surfaceContainerLow)))
                .border(2.dp, c.primary.copy(alpha = .7f), CircleShape)
                .clickable { onAction(MainAction.ToggleService) }, contentAlignment = Alignment.Center) {
                Canvas(Modifier.size(48.dp)) {
                    val w = 6.dp.toPx()
                    val line = Stroke(w, cap = StrokeCap.Round, join = StrokeJoin.Round)
                    if (isRunning) {
                        val p = Path().apply {
                            moveTo(size.width * .5f, 0f)
                            lineTo(size.width * .92f, size.height * .18f)
                            lineTo(size.width * .92f, size.height * .52f)
                            quadraticTo(size.width * .86f, size.height * .84f, size.width * .5f, size.height)
                            quadraticTo(size.width * .14f, size.height * .84f, size.width * .08f, size.height * .52f)
                            lineTo(size.width * .08f, size.height * .18f)
                            close()
                        }
                        drawPath(p, mark, style = line)
                    } else {
                        drawArc(mark, -55f, 290f, false, style = line)
                        drawLine(mark, Offset(size.width / 2, -w), Offset(size.width / 2, size.height / 2), w, StrokeCap.Round)
                    }
                }
            }
        }
        Text(if (isRunning) "Защищено" else "Не подключено", style = MaterialTheme.typography.titleLarge,
            fontWeight = FontWeight.Bold, color = if (isRunning) Color(0xFF4ADE80) else c.onSurface)
        Text(server ?: "Выберите сервер", color = c.onSurfaceVariant, maxLines = 1)
        if (isRunning) TextButton({ onAction(MainAction.TestCurrentServer) }) { Text(status, maxLines = 2) }
    }
}

@Composable
fun AvatarNav(tab: Int, onSelect: (Int) -> Unit) {
    val c = MaterialTheme.colorScheme
    Row(Modifier.fillMaxWidth().navigationBarsPadding().padding(16.dp, 8.dp).clip(CircleShape)
        .background(c.surfaceContainer).border(1.dp, c.outlineVariant, CircleShape).padding(6.dp)) {
        listOf("Главная", "Серверы", "Настройки").forEachIndexed { i, name ->
            val color = if (tab == i) c.primary else c.onSurfaceVariant
            Column(Modifier.weight(1f).clip(CircleShape)
                .background(if (tab == i) c.primaryContainer else Color.Transparent)
                .clickable { onSelect(i) }.padding(vertical = 8.dp),
                horizontalAlignment = Alignment.CenterHorizontally) {
                NavIcon(i, color)
                Text(name, color = color, style = MaterialTheme.typography.labelMedium)
            }
        }
    }
}

@Composable
private fun NavIcon(i: Int, color: Color) {
    if (i == 2) Icon(painterResource(com.v2ray.ang.R.drawable.ic_settings_24dp), null, Modifier.size(24.dp), tint = color)
    else Canvas(Modifier.size(24.dp)) {
        val u = size.width / 24f
        val line = Stroke(2f * u, cap = StrokeCap.Round, join = StrokeJoin.Round)
        if (i == 0) {
            val p = Path().apply {
                moveTo(3f * u, 11f * u); lineTo(12f * u, 3f * u); lineTo(21f * u, 11f * u)
                moveTo(5f * u, 10f * u); lineTo(5f * u, 21f * u); lineTo(19f * u, 21f * u); lineTo(19f * u, 10f * u)
            }
            drawPath(p, color, style = line)
        } else listOf(3f, 14f).forEach { y ->
            drawRoundRect(color, Offset(3f * u, y * u), Size(18f * u, 7f * u), CornerRadius(2f * u), line)
            drawCircle(color, 1.2f * u, Offset(7f * u, (y + 3.5f) * u))
        }
    }
}

@Composable
private fun RowScope.ActionChip(text: String, onClick: () -> Unit) {
    FilledTonalButton(onClick, Modifier.weight(1f).height(36.dp), contentPadding = PaddingValues(4.dp)) {
        Text(text, maxLines = 1)
    }
}

@Composable
fun AvatarProvider(name: String, onAction: (MainAction) -> Unit) {
    val c = MaterialTheme.colorScheme
    val uri = LocalUriHandler.current
    val shape = RoundedCornerShape(22.dp)
    Column(Modifier.fillMaxWidth().padding(16.dp, 4.dp).clip(shape).background(c.surfaceContainer)
        .border(1.dp, c.outlineVariant, shape).padding(12.dp, 4.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text(name, Modifier.weight(1f), fontWeight = FontWeight.Bold, maxLines = 1)
            TextButton({ runCatching { uri.openUri(BOT) } }) { Text("Продлить в боте") }
        }
        Row(Modifier.padding(bottom = 6.dp), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            ActionChip("Обновить") { onAction(MainAction.UpdateSubscriptions) }
            ActionChip("Пинг") { onAction(MainAction.TestRealAllServers) }
            ActionChip("Быстрые ↑") { onAction(MainAction.SortByTestResults) }
        }
    }
}

@Composable
fun AvatarSettings(onNavigate: (MainDestination) -> Unit, modifier: Modifier = Modifier) {
    val c = MaterialTheme.colorScheme
    val uri = LocalUriHandler.current
    val shape = RoundedCornerShape(22.dp)
    val sections = listOf(
        "Подключение" to listOf(MainDestination.Subscriptions, MainDestination.PerAppProxy,
            MainDestination.Routing, MainDestination.UserAssets),
        "Приложение" to listOf(MainDestination.Settings, MainDestination.BackupRestore),
        "Помощь" to listOf(MainDestination.Logcat, MainDestination.About))
    Column(modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(16.dp),
        verticalArrangement = Arrangement.spacedBy(8.dp)) {
        sections.forEach { (title, items) ->
            Text(title, Modifier.padding(start = 8.dp, top = 8.dp), color = c.onSurfaceVariant)
            Column(Modifier.fillMaxWidth().clip(shape).background(c.surfaceContainer)
                .border(1.dp, c.outlineVariant, shape)) {
                items.forEach { d ->
                    Row(Modifier.fillMaxWidth().clickable { onNavigate(d) }.padding(16.dp),
                        verticalAlignment = Alignment.CenterVertically) {
                        Icon(painterResource(d.iconRes), null, tint = c.primary)
                        Text(stringResource(d.labelRes), Modifier.weight(1f).padding(horizontal = 16.dp))
                        Text("›", color = c.onSurfaceVariant)
                    }
                }
            }
        }
        Button({ runCatching { uri.openUri(BOT) } }, Modifier.fillMaxWidth().height(52.dp)) { Text("Наш бот в Telegram") }
    }
}

@Composable
fun AvatarStars() {
    val color = MaterialTheme.colorScheme.primary
    Canvas(Modifier.fillMaxSize()) {
        drawRect(Brush.radialGradient(listOf(color.copy(alpha = .22f), Color.Transparent),
            center = Offset(size.width, 0f), radius = size.width))
        drawRect(Brush.radialGradient(listOf(color.copy(alpha = .14f), Color.Transparent),
            center = Offset(0f, size.height), radius = size.width * .8f))
        repeat(60) { i ->
            val x = (i * 137 % 101) / 101f * size.width
            val y = (i * 89 % 97) / 97f * size.height
            drawCircle(color, (1 + i % 3).dp.toPx() * .6f, Offset(x, y), alpha = .15f + (i % 5) * .08f)
        }
    }
}
'''
if os.path.exists('icon.png'):
    pro=pro.replace('//ICON','Image(painterResource(com.v2ray.ang.R.drawable.avatar_icon), null,\n            Modifier.padding(end = 10.dp).size(36.dp).clip(CircleShape))')
open(B+C+'AvatarPro.kt','w',encoding='utf-8').write(pro)
edit(C+'MainScreen.kt',[
 (r'AvatarPower\(isRunning, displayText, onAction\)','AvatarPower(isRunning, displayText, selectedGuid, onAction)'),
 (r'if \(tab != 2\) AvatarAdd','if (tab == 1 || (tab == 0 && groups.isEmpty())) AvatarAdd'),
])
# убираем рекламу и обновление оригинального v2rayNG из бокового меню
edit(C+'MainDrawer.kt',[(r'\n    MainDestination\.Promotion,',''),(r'\n    MainDestination\.CheckUpdate,','')])
print('v5 OK')

# v6: название подписки из заголовка Profile-Title вместо "import sub"
edit('../../handler/AngConfigManager.kt',[
 (r'uri\.fragment \?: "import sub"','uri.fragment ?: "Подписка"'),
 (r'it\.subscription\.usageInfo = usageInfo\n','''it.subscription.usageInfo = usageInfo
                if (it.subscription.remarks == "Подписка" || it.subscription.remarks == "import sub") {
                    usageInfo?.title?.let { name -> it.subscription.remarks = name }
                }
'''),
])
print('v6 OK')

# v7: своё имя APK внутри zip
g='V2rayNG/app/build.gradle.kts'
t=open(g,encoding='utf-8').read()
old='"v2rayNG_${versionName}${distributionSuffix}_${abi}.apk"'
assert old in t
open(g,'w',encoding='utf-8').write(t.replace(old,'"AvatarVPN-${abi}.apk"'))
print('v7 OK')

# v8: одна панель, индикатор с крестиком, скорость и таймер, свой значок
import glob
J='V2rayNG/app/src/main/java/com/v2ray/ang/'
M=J+'ui/mobile/main/component/'
def sub(p, old, new, count=1):
    t=open(p,encoding='utf-8').read()
    assert old in t,(p,old)
    open(p,'w',encoding='utf-8').write(t.replace(old,new,count))

# все серверы внутри одной панели
sub(M+'AvatarUi.kt','.padding(horizontal = 16.dp, vertical = 4.dp).clip(shape)','.padding(horizontal = 8.dp, vertical = 2.dp).clip(shape)')
sub(M+'AvatarUi.kt','else c.surfaceContainer)','else Color.Transparent)')
sub(M+'AvatarUi.kt','else c.outlineVariant, shape)','else Color.Transparent, shape)')
sub(M+'AvatarPro.kt','.padding(16.dp, 4.dp).clip(shape).background(c.surfaceContainer)\n        .border(1.dp, c.outlineVariant, shape).padding(12.dp, 4.dp)','.padding(16.dp, 4.dp)')
S=M+'MainScreen.kt'
sub(S,'if (groups.isNotEmpty()) AvatarProvider','''Column(Modifier.weight(1f).padding(12.dp, 0.dp, 12.dp, 6.dp).avatarPanel()) {
                        AvatarBusy(isLoading, uiState.isTesting) { mainViewModel.cancelAllPing() }
                        if (groups.isNotEmpty()) AvatarProvider''')
sub(S,'\n                    }\n                }\n                if (tab == 2)','\n                        }\n                    }\n                }\n                if (tab == 2)')

# скорость и время подключения
for p in glob.glob(J+'**/*.kt', recursive=True):
    t=open(p,encoding='utf-8').read()
    old='decodeSettingsBool(AppConfig.PREF_SPEED_ENABLED)'
    if old in t:
        open(p,'w',encoding='utf-8').write(t.replace(old,'decodeSettingsBool(AppConfig.PREF_SPEED_ENABLED, true)'))
N=J+'handler/NotificationManager.kt'
sub(N,'val proxyTotal = proxyUplink + proxyDownlink','''MmkvManager.encodeSettings("avatar_speed", "${(proxyUplink / sinceLastQueryInSeconds).toLong()}:${(proxyDownlink / sinceLastQueryInSeconds).toLong()}")
        val proxyTotal = proxyUplink + proxyDownlink''')
sub(J+'core/CoreServiceManager.kt','NotificationManager.showNotification(currentConfig)','''NotificationManager.showNotification(currentConfig)
            com.v2ray.ang.handler.MmkvManager.encodeSettings("avatar_since", System.currentTimeMillis())
            com.v2ray.ang.handler.MmkvManager.encodeSettings("avatar_speed", "0:0")''')

P=M+'AvatarPro.kt'
sub(P,'Modifier.size(172.dp)','Modifier.size(156.dp)')
sub(P,'Modifier.size(124.dp)','Modifier.size(112.dp)')
sub(P,'        Box(Modifier.size(156.dp)','        if (isRunning) AvatarStats()\n        Box(Modifier.size(156.dp)')
if os.path.exists('icon.png'):
    sub(P,'\n            }\n        }\n        Text(if (isRunning)','\n                if (isRunning) Image(painterResource(com.v2ray.ang.R.drawable.avatar_icon), null, Modifier.fillMaxSize())\n            }\n        }\n        Text(if (isRunning)')
open(P,'a',encoding='utf-8').write('''
@Composable
fun Modifier.avatarPanel(): Modifier {
    val c = MaterialTheme.colorScheme
    val shape = RoundedCornerShape(24.dp)
    return clip(shape).background(c.surfaceContainer).border(1.dp, c.outlineVariant, shape)
}

@Composable
fun AvatarBusy(loading: Boolean, testing: Boolean, onCancelPing: () -> Unit) {
    var hidden by remember(loading, testing) { mutableStateOf(false) }
    if (hidden || !(loading || testing)) return
    Row(Modifier.fillMaxWidth().padding(16.dp, 2.dp), verticalAlignment = Alignment.CenterVertically) {
        CircularProgressIndicator(Modifier.size(20.dp), strokeWidth = 2.dp)
        Text(if (testing) "Проверяю пинг…" else "Обновляю подписку…", Modifier.weight(1f).padding(horizontal = 12.dp))
        TextButton({ if (testing) onCancelPing(); hidden = true }) { Text("✕") }
    }
}

private fun rate(b: Long) = when {
    b >= 1_000_000 -> "%.1f MB/s".format(b / 1e6)
    b >= 1_000 -> "%.0f KB/s".format(b / 1e3)
    else -> "$b B/s"
}

@Composable
private fun AvatarStats() {
    var time by remember { mutableStateOf("00:00") }
    var up by remember { mutableStateOf("0 B/s") }
    var down by remember { mutableStateOf("0 B/s") }
    LaunchedEffect(Unit) {
        while (true) {
            val since = MmkvManager.decodeSettingsLong("avatar_since", System.currentTimeMillis())
            val s = ((System.currentTimeMillis() - since) / 1000).coerceAtLeast(0)
            time = if (s >= 3600) "%d:%02d:%02d".format(s / 3600, s / 60 % 60, s % 60) else "%02d:%02d".format(s / 60, s % 60)
            val v = MmkvManager.decodeSettingsString("avatar_speed")?.split(":")
            up = rate(v?.getOrNull(0)?.toLongOrNull() ?: 0L)
            down = rate(v?.getOrNull(1)?.toLongOrNull() ?: 0L)
            kotlinx.coroutines.delay(1000)
        }
    }
    Row(Modifier.fillMaxWidth().padding(horizontal = 24.dp), horizontalArrangement = Arrangement.SpaceBetween) {
        Text("↑ " + up)
        Text("◷ " + time, fontWeight = FontWeight.Bold)
        Text("↓ " + down)
    }
}
''')

# значок в шторке и плитке: звезда с буквой A
open('V2rayNG/app/src/main/res/drawable/ic_avatar_stat.xml','w').write('''<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#FFFFFFFF" android:fillType="evenOdd" android:pathData="M12,1Q13.5,10.5 23,12Q13.5,13.5 12,23Q10.5,13.5 1,12Q10.5,10.5 12,1Z M12,9L14.3,15L13.1,15L12,11.8L10.9,15L9.7,15Z"/>
</vector>
''')
for p in glob.glob(J+'**/*.kt', recursive=True)+['V2rayNG/app/src/main/AndroidManifest.xml']:
    t=open(p,encoding='utf-8').read()
    if 'drawable.ic_stat_name' in t or '@drawable/ic_stat_name' in t:
        open(p,'w',encoding='utf-8').write(t.replace('drawable.ic_stat_name','drawable.ic_avatar_stat').replace('@drawable/ic_stat_name','@drawable/ic_avatar_stat'))
print('v8 OK')
sub(J+'ui/mobile/SettingsActivity.kt','rememberMmkvBool(AppConfig.PREF_SPEED_ENABLED, false)','rememberMmkvBool(AppConfig.PREF_SPEED_ENABLED, true)')
print('v8b OK')

# v9: одна панель подписки как на скрине, компактные серверы, кнопки внизу
A=M+'AvatarPro.kt'
sub(M+'AvatarUi.kt','.padding(horizontal = 16.dp), horizontalArrangement','.padding(horizontal = 12.dp), horizontalArrangement')
sub(M+'AvatarUi.kt','val shape = RoundedCornerShape(18.dp)','val shape = RoundedCornerShape(14.dp)')
sub(M+'AvatarUi.kt','val tall = Modifier.height(54.dp)','val tall = Modifier.height(46.dp)')
sub(M+'AvatarUi.kt','Text("QR") }\n    }\n    if (open)','Text("▦") }\n    }\n    if (open)')
sub(A,'        FilledTonalIconButton(onClick = onRefresh) { Text("⟳", style = MaterialTheme.typography.titleLarge) }\n','')
edit(C+'AvatarPro.kt',[(r'(?s)Text\(if \(isRunning\) "Защищено".*?if \(isRunning\) TextButton',
 'Text(if (isRunning) server ?: "Подключено" else "Нажмите для подключения",\n            style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold,\n            color = if (isRunning) c.primary else c.onSurfaceVariant)\n        if (isRunning) TextButton')])
sub(J+'handler/AngConfigManager.kt','usageInfo = SubscriptionInfoParser.parse(','MmkvManager.encodeSettings("avatar_note_${it.guid}", headers["Announce"])\n                usageInfo = SubscriptionInfoParser.parse(')
edit(C+'MainScreen.kt',[
 (r'(?s)Column\(Modifier\.weight\(1f\)\.padding\(12\.dp, 0\.dp, 12\.dp, 6\.dp\)\.avatarPanel\(\)\).*?\n                        \}\n                    \}\n                \}\n                if \(tab == 2\)',
  '''AvatarList(Modifier.weight(1f), tab == 0, selectedGuid, uiState.isTesting, isLoading, searchQuery, onAction,
                            onNavigate, { mainViewModel.cancelAllPing() }) { guid, profile -> shareTarget = Triple(guid, profile, true) }
                    }
                }
                if (tab == 2)'''),
 (r'if \(tab == 1 \|\| \(tab == 0 && groups\.isEmpty\(\)\)\) AvatarAdd','if (tab != 2 && groups.isEmpty()) AvatarAdd'),
])
open(M+'AvatarList.kt','w',encoding='utf-8').write('''package com.v2ray.ang.ui.mobile.main.component

import androidx.compose.animation.core.*
import androidx.compose.foundation.*
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.rotate
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.platform.LocalUriHandler
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.v2ray.ang.AppConfig
import com.v2ray.ang.dto.entities.ProfileItem
import com.v2ray.ang.dto.entities.SubscriptionItem
import com.v2ray.ang.handler.MmkvManager
import com.v2ray.ang.ui.mobile.main.MainAction
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import kotlinx.coroutines.delay

@Composable
fun AvatarList(modifier: Modifier, home: Boolean, selected: String?, testing: Boolean, loading: Boolean, query: String,
    onAction: (MainAction) -> Unit, onNavigate: (MainDestination) -> Unit, onCancel: () -> Unit,
    onMore: (String, ProfileItem) -> Unit) {
    var tick by remember { mutableIntStateOf(0) }
    var closed by rememberSaveable { mutableStateOf("") }
    LaunchedEffect(Unit) { while (true) { delay(800); tick++ } }
    val subs = remember(tick) {
        MmkvManager.decodeSubscriptions().filter {
            it.guid != AppConfig.DEFAULT_SUBSCRIPTION_ID || MmkvManager.decodeServerList(it.guid).isNotEmpty()
        }
    }
    val c = MaterialTheme.colorScheme
    Column(modifier.fillMaxWidth().verticalScroll(rememberScrollState()), verticalArrangement = Arrangement.spacedBy(8.dp)) {
        if (home && subs.isNotEmpty()) Text("ТЕКУЩАЯ ПОДПИСКА", Modifier.padding(start = 18.dp),
            color = c.onSurfaceVariant, fontSize = 12.sp, fontWeight = FontWeight.Bold)
        subs.forEach { sub ->
            key(sub.guid) {
                val open = sub.guid !in closed
                Column(Modifier.fillMaxWidth().padding(horizontal = 12.dp).avatarPanel().padding(8.dp)) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Text((if (open) "▾  " else "▸  ") + sub.subscription.remarks,
                            Modifier.weight(1f).clickable {
                                closed = if (open) closed + sub.guid + ";" else closed.replace(sub.guid + ";", "")
                            }.padding(6.dp), fontWeight = FontWeight.Bold, maxLines = 1)
                        SubButtons(sub.guid, testing, loading, onAction, onNavigate, onCancel) { tick++ }
                    }
                    SubInfo(sub.guid, sub.subscription)
                    if (open) MmkvManager.decodeServerList(sub.guid).forEach { id ->
                        val p = MmkvManager.decodeServerConfig(id)
                        if (p != null && p.remarks.contains(query, true)) ServerLine(p, id == selected,
                            MmkvManager.decodeServerAffiliationInfo(id)?.testDelayMillis ?: 0L,
                            { onAction(MainAction.SelectServer(id)) }, { onMore(id, p) })
                    }
                }
            }
        }
        if (subs.isNotEmpty()) AvatarAdd(onAction)
        Spacer(Modifier.height(4.dp))
    }
}

@Composable
private fun spin(): Float {
    val a by rememberInfiniteTransition(label = "spin").animateFloat(
        0f, 360f, infiniteRepeatable(tween(900, easing = LinearEasing)), label = "a")
    return a
}

@Composable
private fun RoundBtn(onClick: () -> Unit, content: @Composable () -> Unit) {
    Box(Modifier.padding(start = 5.dp).size(32.dp).clip(CircleShape)
        .background(MaterialTheme.colorScheme.surfaceContainerHighest).clickable(onClick = onClick),
        contentAlignment = Alignment.Center) { content() }
}

@Composable
private fun SubButtons(guid: String, testing: Boolean, loading: Boolean, onAction: (MainAction) -> Unit,
    onNavigate: (MainDestination) -> Unit, onCancel: () -> Unit, changed: () -> Unit) {
    val c = MaterialTheme.colorScheme
    val uri = LocalUriHandler.current
    var menu by remember { mutableStateOf(false) }
    var confirm by remember { mutableStateOf(false) }
    val angle = if (loading) spin() else 0f
    RoundBtn({ onAction(MainAction.UpdateSubscriptions) }) {
        Icon(painterResource(com.v2ray.ang.R.drawable.ic_restore_24dp), null,
            Modifier.size(18.dp).rotate(angle), tint = c.primary)
    }
    RoundBtn({
        if (testing) onCancel() else {
            onAction(MainAction.SelectGroup(guid))
            onAction(MainAction.TestRealAllServers)
        }
    }) {
        if (testing) {
            CircularProgressIndicator(Modifier.size(28.dp), strokeWidth = 2.dp)
            Text("✕", fontSize = 12.sp)
        } else Canvas(Modifier.size(18.dp)) {
            val w = 2.dp.toPx()
            drawArc(c.primary, 150f, 240f, false, style = Stroke(w, cap = StrokeCap.Round))
            drawLine(c.primary, center, Offset(size.width * .74f, size.height * .28f), w, StrokeCap.Round)
        }
    }
    Box {
        RoundBtn({ menu = true }) { Text("⋯", color = c.primary) }
        DropdownMenu(menu, { menu = false }) {
            listOf<Pair<String, () -> Unit>>(
                "Изменить" to { onNavigate(MainDestination.Subscriptions) },
                "Сортировать по пингу" to { onAction(MainAction.SortByTestResults) },
                "Продлить в боте" to { runCatching { uri.openUri("https://t.me/VPNAvatar_bot") }; Unit },
                "Удалить" to { confirm = true }
            ).forEach { (title, act) -> DropdownMenuItem({ Text(title) }, { menu = false; act() }) }
        }
    }
    if (confirm) AlertDialog(onDismissRequest = { confirm = false }, title = { Text("Удалить подписку?") },
        confirmButton = {
            TextButton({
                confirm = false
                MmkvManager.removeSubscription(guid)
                onAction(MainAction.RefreshGroups)
                changed()
            }) { Text("Удалить") }
        },
        dismissButton = { TextButton({ confirm = false }) { Text("Отмена") } })
}

@Composable
private fun SubInfo(guid: String, s: SubscriptionItem) {
    val c = MaterialTheme.colorScheme
    s.usageInfo?.let { u ->
        val used = u.upload + u.download
        Row(Modifier.padding(6.dp, 2.dp), verticalAlignment = Alignment.CenterVertically) {
            Text(if (u.expire > 0) "${(u.expire - System.currentTimeMillis() / 1000).coerceAtLeast(0) / 86400} дн." else "∞",
                fontSize = 12.sp, color = c.onSurfaceVariant)
            LinearProgressIndicator(progress = { if (u.total > 0) (used.toFloat() / u.total).coerceIn(0f, 1f) else 0f },
                modifier = Modifier.weight(1f).padding(horizontal = 8.dp))
            Text("%.2f GB / ".format(used / 1073741824.0) +
                if (u.total > 0) "%.0f GB".format(u.total / 1073741824.0) else "∞",
                fontSize = 12.sp, color = c.onSurfaceVariant)
        }
    }
    val note = MmkvManager.decodeSettingsString("avatar_note_" + guid)?.let {
        if (it.startsWith("base64:"))
            runCatching { String(android.util.Base64.decode(it.drop(7), android.util.Base64.DEFAULT)) }.getOrNull()
        else it
    }
    if (!note.isNullOrBlank()) Text(note, Modifier.padding(6.dp, 4.dp), color = c.onSurfaceVariant,
        fontSize = 13.sp, lineHeight = 17.sp, fontWeight = FontWeight.Bold)
    if (s.lastUpdated > 0) Text(
        SimpleDateFormat("dd.MM.yy, HH:mm", Locale.getDefault()).format(Date(s.lastUpdated)) +
            " · " + MmkvManager.decodeServerList(guid).size,
        Modifier.fillMaxWidth().padding(6.dp, 2.dp), textAlign = TextAlign.End, fontSize = 11.sp, color = c.onSurfaceVariant)
}

@OptIn(ExperimentalFoundationApi::class)
@Composable
private fun ServerLine(p: ProfileItem, sel: Boolean, ms: Long, onClick: () -> Unit, onLong: () -> Unit) {
    val c = MaterialTheme.colorScheme
    val shape = RoundedCornerShape(14.dp)
    val first = p.remarks.takeIf { it.isNotEmpty() }?.codePointAt(0) ?: 0
    val flag = first in 0x1F1E6..0x1F1FF && p.remarks.length >= 4
    Row(Modifier.fillMaxWidth().clip(shape).background(if (sel) c.primaryContainer else Color.Transparent)
        .border(1.dp, if (sel) c.primary else Color.Transparent, shape)
        .combinedClickable(onClick = onClick, onLongClick = onLong).padding(8.dp, 6.dp),
        verticalAlignment = Alignment.CenterVertically) {
        Box(Modifier.size(30.dp).clip(RoundedCornerShape(9.dp)).background(c.surfaceContainerHighest),
            contentAlignment = Alignment.Center) { Text(if (flag) p.remarks.take(4) else "🌐", fontSize = 15.sp) }
        Column(Modifier.weight(1f).padding(horizontal = 10.dp)) {
            Text(if (flag) p.remarks.drop(4).trim() else p.remarks, fontSize = 14.sp, lineHeight = 17.sp,
                fontWeight = FontWeight.Bold, maxLines = 1)
            Text(listOfNotNull(p.configType.name, p.network, p.security).filter { it.isNotEmpty() }
                .joinToString(" · ") { it.uppercase() }, fontSize = 11.sp, lineHeight = 13.sp,
                color = c.primary, maxLines = 1)
        }
        if (ms != 0L) Text(if (ms < 0) "n/a" else "● $ms ms", fontSize = 12.sp,
            color = if (ms < 0 || ms > 500) Color(0xFFFF5A67) else if (ms > 120) Color(0xFFF2C94C) else Color(0xFF4ADE80))
    }
}
''')
print('v9 OK')

# v10: без аватарки в кнопке и заголовке, свой значок в уведомлении, «Продолжить»
for p, rx in [(M+'AvatarPro.kt', r'(if \(isRunning\) )?Image\(painterResource\(com\.v2ray\.ang\.R\.drawable\.avatar_icon\), null,\s*Modifier[.\w() =]*?(fillMaxSize\(\)|clip\(CircleShape\))\)'),
              (M+'MainDrawer.kt', r'(?s) +Image\(\s*painter = painterResource\(R\.drawable\.avatar_icon\).*?\n {20}\)\n')]:
    t=open(p,encoding='utf-8').read()
    open(p,'w',encoding='utf-8').write(re.sub(rx,'',t))

for p in glob.glob(J+'**/*.kt', recursive=True):
    t=open(p,encoding='utf-8').read()
    if re.search(r'drawable\.ic_stat_(proxy|direct)', t):
        open(p,'w',encoding='utf-8').write(re.sub(r'drawable\.ic_stat_(proxy|direct)','drawable.ic_avatar_stat',t))
open('V2rayNG/app/src/main/res/drawable/ic_avatar_stat.xml','w').write('''<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#FFFFFFFF" android:fillType="evenOdd" android:pathData="M12,0Q13.8,10.2 24,12Q13.8,13.8 12,24Q10.2,13.8 0,12Q10.2,10.2 12,0Z M12,5Q13.6,10.4 19,12Q13.6,13.6 12,19Q10.4,13.6 5,12Q10.4,10.4 12,5Z"/>
    <path android:fillColor="#FFFFFFFF" android:pathData="M12,8.8L14.2,14.4L13,14.4L12,11.6L11,14.4L9.8,14.4Z"/>
    <path android:fillColor="#FFFFFFFF" android:pathData="M8.8,13Q12,12.6 15.6,11Q12.6,13.8 8.8,13Z"/>
</vector>
''')

sub(N,'.setSmallIcon(R.drawable.ic_avatar_stat)\n','.setSmallIcon(R.drawable.ic_avatar_stat)\n            .setColor(0xFF1747C9.toInt())\n')
sub(N,'mBuilder = NotificationCompat.Builder(service, channelId)','''(service.getSystemService(android.content.Context.NOTIFICATION_SERVICE) as android.app.NotificationManager)
            .cancel(com.v2ray.ang.receiver.AvatarPauseReceiver.ID)
        mBuilder = NotificationCompat.Builder(service, channelId)''')
sub(N,'NOTIFICATION_PENDING_INTENT_STOP_V2RAY, stopV2RayIntent, flags)','''NOTIFICATION_PENDING_INTENT_STOP_V2RAY,
            Intent(service, com.v2ray.ang.receiver.AvatarPauseReceiver::class.java), flags)''')
sub('V2rayNG/app/src/main/AndroidManifest.xml','</application>','    <receiver android:name="com.v2ray.ang.receiver.AvatarPauseReceiver" android:exported="false" />\n    </application>')
open(J+'receiver/AvatarPauseReceiver.kt','w',encoding='utf-8').write('''package com.v2ray.ang.receiver

import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.os.Build
import androidx.core.app.NotificationCompat
import com.v2ray.ang.AppConfig
import com.v2ray.ang.R
import com.v2ray.ang.core.LauncherManager

// «Остановить» в уведомлении: выключает VPN и оставляет уведомление с кнопкой «Продолжить»
class AvatarPauseReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        val manager = context.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
        if (intent.action == RESUME) {
            manager.cancel(ID)
            LauncherManager.startServiceFromToggle(context)
            return
        }
        context.sendBroadcast(Intent(AppConfig.BROADCAST_ACTION_SERVICE)
            .setPackage(context.packageName).putExtra("key", AppConfig.MSG_STATE_STOP))
        if (Build.VERSION.SDK_INT >= 26) manager.createNotificationChannel(
            NotificationChannel(CHANNEL, "Пауза VPN", NotificationManager.IMPORTANCE_LOW))
        val resume = PendingIntent.getBroadcast(context, 1,
            Intent(context, AvatarPauseReceiver::class.java).setAction(RESUME), PendingIntent.FLAG_IMMUTABLE)
        val open = PendingIntent.getActivity(context, 2,
            context.packageManager.getLaunchIntentForPackage(context.packageName) ?: Intent(), PendingIntent.FLAG_IMMUTABLE)
        manager.notify(ID, NotificationCompat.Builder(context, CHANNEL)
            .setSmallIcon(R.drawable.ic_avatar_stat)
            .setColor(0xFF1747C9.toInt())
            .setContentTitle("Avatar VPN")
            .setContentText("VPN остановлен")
            .setContentIntent(open)
            .addAction(R.drawable.ic_play_24dp, "Продолжить", resume)
            .build())
    }

    companion object {
        const val ID = 4711
        private const val CHANNEL = "avatar_pause"
        private const val RESUME = "resume"
    }
}
''')
print('v10 OK')

# v11: спокойный дизайн и кольцо подключения
T=J+'ui/mobile/compose/Theme.kt'
t=open(T,encoding='utf-8').read()
a=t.index('private val DarkColor'); b=t.index('// Semantic Colors'); block=t[a:b]
for k,v in dict(primary='4C8DFF',onPrimary='FFFFFF',primaryContainer='18233B',onPrimaryContainer='DCE7FF',secondaryContainer='18233B',
    background='0B0E15',surface='0B0E15',onSurface='EDF0F7',onSurfaceVariant='858DA0',outlineVariant='1F2533',
    surfaceContainer='131824',surfaceContainerHigh='181E2C',surfaceContainerHighest='222A3B').items():
    block=re.sub(r'(\b%s = Color\(0xFF)\w{6}'%k, lambda m:m.group(1)+v, block)
open(T,'w',encoding='utf-8').write(t[:a]+block+t[b:])

L=M+'AvatarList.kt'; A=M+'AvatarPro.kt'
sub(M+'MainScreen.kt','\n                AvatarStars()','')
sub(A,'color = MaterialTheme.colorScheme.primary,\n            style = MaterialTheme.typography.headlineSmall','color = MaterialTheme.colorScheme.onSurface,\n            style = MaterialTheme.typography.titleLarge')
sub(A,'return clip(shape).background(c.surfaceContainer).border(1.dp, c.outlineVariant, shape)','return clip(shape).background(c.surfaceContainer)')
sub(A,'.border(1.dp, c.outlineVariant, CircleShape)','')
sub(A,'\n                .border(1.dp, c.outlineVariant, shape)) {',') {')
t=open(L,encoding='utf-8').read()
t,n=re.subn(r'(?s)if \(home && subs\.isNotEmpty\(\)\) Text\("ТЕКУЩАЯ ПОДПИСКА".*?FontWeight\.Bold\)\n','',t); assert n==1
open(L,'w',encoding='utf-8').write(t)
sub(L,'s.usageInfo?.let { u ->','s.usageInfo?.takeIf { it.total > 0 || MmkvManager.decodeSettingsString("avatar_note_" + guid).isNullOrBlank() }?.let { u ->')
sub(L,'LinearProgressIndicator(progress =','if (u.total <= 0) Spacer(Modifier.weight(1f)) else LinearProgressIndicator(progress =')
sub(L,'fontSize = 13.sp, lineHeight = 17.sp, fontWeight = FontWeight.Bold)','fontSize = 13.sp, lineHeight = 17.sp)')
sub(L,'SimpleDateFormat("dd.MM.yy, HH:mm", Locale.getDefault()).format(Date(s.lastUpdated)) +\n            " · " + MmkvManager.decodeServerList(guid).size,','"Серверов: " + MmkvManager.decodeServerList(guid).size + " · обновлено " +\n            SimpleDateFormat("dd.MM, HH:mm", Locale.getDefault()).format(Date(s.lastUpdated)),')
sub(L,'textAlign = TextAlign.End','textAlign = TextAlign.Start')
sub(L,'.border(1.dp, if (sel) c.primary else Color.Transparent, shape)\n        ','')
sub(L,'fontWeight = FontWeight.Bold, maxLines = 1)\n            Text(listOfNotNull','fontWeight = FontWeight.SemiBold, color = if (sel) c.primary else c.onSurface, maxLines = 1)\n            Text(listOfNotNull')
sub(L,'color = c.primary, maxLines = 1)','color = c.onSurfaceVariant, maxLines = 1)')

parts=re.split(r'\n(?=@)', open(A,encoding='utf-8').read())
open(A,'w',encoding='utf-8').write('\n'.join(p for p in parts if 'fun AvatarPower(' not in p and 'fun AvatarStats(' not in p))
open(M+'AvatarConnect.kt','w',encoding='utf-8').write('''package com.v2ray.ang.ui.mobile.main.component

import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.*
import androidx.compose.foundation.*
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.*
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.v2ray.ang.handler.MmkvManager
import com.v2ray.ang.ui.mobile.main.MainAction
import kotlinx.coroutines.delay

@Composable
private fun turning(): Float {
    val a by rememberInfiniteTransition(label = "c").animateFloat(
        0f, 360f, infiniteRepeatable(tween(1000, easing = LinearEasing)), label = "c")
    return a
}

@Composable
fun AvatarPower(isRunning: Boolean, status: String, selected: String?, onAction: (MainAction) -> Unit) {
    val c = MaterialTheme.colorScheme
    var pending by remember { mutableStateOf(false) }
    LaunchedEffect(isRunning) { pending = false }
    LaunchedEffect(pending) { if (pending) { delay(10000); pending = false } }
    val connecting = pending && !isRunning
    val ring by animateFloatAsState(if (isRunning) 360f else 0f, tween(900), label = "ring")
    val fill by animateColorAsState(if (isRunning) c.primary else c.surfaceContainer, tween(600), label = "fill")
    val spin = if (connecting) turning() else 0f
    val server = remember(selected) { selected?.let { MmkvManager.decodeServerConfig(it)?.remarks } }
    val idle = stringResource(com.v2ray.ang.R.string.connection_connected)
    Column(Modifier.fillMaxWidth().padding(bottom = 8.dp), horizontalAlignment = Alignment.CenterHorizontally) {
        Box(Modifier.height(24.dp)) { if (isRunning) AvatarStats() }
        Spacer(Modifier.height(10.dp))
        Box(Modifier.size(148.dp).clip(CircleShape).clickable {
            if (!isRunning) pending = true
            onAction(MainAction.ToggleService)
        }, contentAlignment = Alignment.Center) {
            Canvas(Modifier.fillMaxSize()) {
                val w = 5.dp.toPx()
                val at = Offset(w / 2, w / 2)
                val box = Size(size.width - w, size.height - w)
                drawArc(c.surfaceContainerHighest, 0f, 360f, false, at, box, style = Stroke(w))
                if (connecting || ring > 0f) drawArc(c.primary, if (connecting) spin - 90f else -90f,
                    if (connecting) 90f else ring, false, at, box, style = Stroke(w, cap = StrokeCap.Round))
            }
            Box(Modifier.size(122.dp).clip(CircleShape).background(fill), contentAlignment = Alignment.Center) {
                Canvas(Modifier.size(44.dp)) {
                    val w = 5.dp.toPx()
                    val line = Stroke(w, cap = StrokeCap.Round, join = StrokeJoin.Round)
                    if (isRunning) {
                        val p = Path().apply {
                            moveTo(size.width * .5f, 0f)
                            lineTo(size.width * .92f, size.height * .18f)
                            lineTo(size.width * .92f, size.height * .52f)
                            quadraticTo(size.width * .86f, size.height * .84f, size.width * .5f, size.height)
                            quadraticTo(size.width * .14f, size.height * .84f, size.width * .08f, size.height * .52f)
                            lineTo(size.width * .08f, size.height * .18f)
                            close()
                        }
                        drawPath(p, Color.White, style = line)
                    } else {
                        drawArc(c.onSurface, -55f, 290f, false, style = line)
                        drawLine(c.onSurface, Offset(size.width / 2, 0f), Offset(size.width / 2, size.height / 2), w, StrokeCap.Round)
                    }
                }
            }
        }
        Spacer(Modifier.height(10.dp))
        Text(if (connecting) "Подключение…" else if (isRunning) server ?: "Подключено" else "Не подключено",
            style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.SemiBold, maxLines = 1)
        if (isRunning) TextButton({ onAction(MainAction.TestCurrentServer) }) {
            Text(if (status == idle) "Проверить соединение" else status, textAlign = TextAlign.Center, maxLines = 2)
        } else Text(server ?: "Выберите сервер", color = c.onSurfaceVariant, maxLines = 1)
    }
}

@Composable
private fun AvatarStats() {
    var time by remember { mutableStateOf("00:00") }
    var up by remember { mutableStateOf("0 B/s") }
    var down by remember { mutableStateOf("0 B/s") }
    fun rate(b: Long) = if (b >= 1_000_000) "%.1f MB/s".format(b / 1e6) else if (b >= 1_000) "%.0f KB/s".format(b / 1e3) else "$b B/s"
    LaunchedEffect(Unit) {
        while (true) {
            val since = MmkvManager.decodeSettingsLong("avatar_since", System.currentTimeMillis())
            val s = ((System.currentTimeMillis() - since) / 1000).coerceAtLeast(0)
            time = if (s >= 3600) "%d:%02d:%02d".format(s / 3600, s / 60 % 60, s % 60) else "%02d:%02d".format(s / 60, s % 60)
            val v = MmkvManager.decodeSettingsString("avatar_speed")?.split(":")
            up = rate(v?.getOrNull(0)?.toLongOrNull() ?: 0L)
            down = rate(v?.getOrNull(1)?.toLongOrNull() ?: 0L)
            delay(1000)
        }
    }
    val muted = MaterialTheme.colorScheme.onSurfaceVariant
    Row(Modifier.fillMaxWidth().padding(horizontal = 28.dp), horizontalArrangement = Arrangement.SpaceBetween,
        verticalAlignment = Alignment.CenterVertically) {
        Text("↑ " + up, color = muted, fontSize = 13.sp)
        Text(time, fontSize = 16.sp, fontWeight = FontWeight.SemiBold)
        Text("↓ " + down, color = muted, fontSize = 13.sp)
    }
}
''')
print('v11 OK')

# v12: значок из твоего логотипа, аватарка в круге, название службы
import base64
x='V2rayNG/app/src/main/res/drawable/ic_avatar_stat.xml'
os.remove(x)
os.makedirs('V2rayNG/app/src/main/res/drawable-nodpi', exist_ok=True)
open('V2rayNG/app/src/main/res/drawable-nodpi/ic_avatar_stat.png','wb').write(base64.b64decode(
    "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"))
for p in [N, J+'receiver/AvatarPauseReceiver.kt']:
    sub(p,'0xFF1747C9.toInt()','0xFF0A1A55.toInt()')
for p in glob.glob('V2rayNG/app/src/main/res/values*/strings.xml'):
    t=open(p,encoding='utf-8').read()
    open(p,'w',encoding='utf-8').write(re.sub(r'(<string name="notification_channel_service">)[^<]*(</string>)', r'\1Avatar VPN Client\2', t))
print('v12 OK')

# v13: шрифт Montserrat везде и выбор темы
import urllib.request, hashlib
os.makedirs('V2rayNG/app/src/main/res/font', exist_ok=True)
for w, h in (('SemiBold','b4e1563393d73fdff491a869441245aef31add2ec03d9c97a6dae4de07c52fd0'),
             ('Bold','bc6e854971cea46b463be6f9eef4d9cd52f51cfc1fc0dd90c9d3e6483dc0ec61'),
             ('ExtraBold','d3ac6a843d3ba6d5cafd44cf39e437055c8aed7e261010f595f57d3c7b3e2c1b')):
    data=urllib.request.urlopen('https://raw.githubusercontent.com/JulietaUla/Montserrat/555facfb2a18c72c3c0380f0d9c0f060453a9058/fonts/ttf/Montserrat-%s.ttf'%w, timeout=60).read()
    assert hashlib.sha256(data).hexdigest()==h, w
    open('V2rayNG/app/src/main/res/font/montserrat_%s.ttf'%w.lower(),'wb').write(data)

K=J+'ui/mobile/compose/'
styles='displayLarge displayMedium displaySmall headlineLarge headlineMedium headlineSmall titleLarge titleMedium titleSmall bodyLarge bodyMedium bodySmall labelLarge labelMedium labelSmall'.split()
base=dict(primaryContainer='DCE7FF',onPrimaryContainer='0A1A55',secondaryContainer='DCE7FF',onSecondaryContainer='0A1A55')
light=dict(base,primary='1F5FE0',onPrimary='FFFFFF',background='F3F5FA',onBackground='121826',surface='F3F5FA',onSurface='121826',
    onSurfaceVariant='5B6478',outlineVariant='DDE2EC',surfaceContainerLow='FFFFFF',surfaceContainer='FFFFFF',surfaceContainerHigh='EDF0F7',surfaceContainerHighest='E6EAF3')
dark=dict(primary='4C8DFF',onPrimary='FFFFFF',primaryContainer='1C2A45',onPrimaryContainer='DCE7FF',secondaryContainer='1C2A45',onSecondaryContainer='DCE7FF',
    background='0E0E10',onBackground='F2F2F4',surface='0E0E10',onSurface='F2F2F4',onSurfaceVariant='9A9AA2',outlineVariant='2A2A30',
    surfaceContainerLow='141417',surfaceContainer='1A1A1E',surfaceContainerHigh='222227',surfaceContainerHighest='2C2C32')
scheme=lambda d: ', '.join('%s = Color(0xFF%s)'%kv for kv in d.items())
open(K+'AvatarTheme.kt','w',encoding='utf-8').write('''package com.v2ray.ang.ui.mobile.compose

import androidx.compose.material3.*
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.Font
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import com.v2ray.ang.R
import com.v2ray.ang.handler.MmkvManager

object AvatarThemeState {
    var mode by mutableStateOf(MmkvManager.decodeSettingsString("avatar_theme") ?: "blue")
        private set

    fun select(value: String) {
        mode = value
        MmkvManager.encodeSettings("avatar_theme", value)
    }
}

private val Montserrat = FontFamily(
    Font(R.font.montserrat_semibold, FontWeight.Normal),
    Font(R.font.montserrat_bold, FontWeight.Medium),
    Font(R.font.montserrat_bold, FontWeight.SemiBold),
    Font(R.font.montserrat_extrabold, FontWeight.Bold),
)

val AvatarTypography: Typography = Typography().let { t ->
    t.copy(%s)
}

val AvatarLight = lightColorScheme(%s)
val AvatarDark = darkColorScheme(%s)
''' % (', '.join('%s = t.%s.copy(fontFamily = Montserrat)'%(s,s) for s in styles), scheme(light), scheme(dark)))

T=K+'Theme.kt'
sub(T,'darkTheme: Boolean = true','darkTheme: Boolean = AvatarThemeState.mode != "light"')
sub(T,'darkTheme -> DarkColor\n        else -> LightColor','AvatarThemeState.mode == "dark" -> AvatarDark\n        darkTheme -> DarkColor\n        else -> AvatarLight')
sub(T,'colorScheme = colorScheme\n        )','colorScheme = colorScheme,\n            typography = AvatarTypography\n        )')

A=M+'AvatarPro.kt'
sub(A,'import com.v2ray.ang.handler.MmkvManager','import com.v2ray.ang.handler.MmkvManager\nimport com.v2ray.ang.ui.mobile.compose.AvatarThemeState')
sub(A,'        sections.forEach { (title, items) ->','''        Text("Тема", Modifier.padding(start = 8.dp, top = 8.dp), color = c.onSurfaceVariant)
        Column(Modifier.fillMaxWidth().clip(shape).background(c.surfaceContainer)) {
            listOf("blue" to "Системная (тёмно-синяя)", "light" to "Светлая", "dark" to "Тёмная").forEach { (value, label) ->
                Row(Modifier.fillMaxWidth().clickable { AvatarThemeState.select(value) }.padding(16.dp, 6.dp),
                    verticalAlignment = Alignment.CenterVertically) {
                    Text(label, Modifier.weight(1f))
                    RadioButton(selected = AvatarThemeState.mode == value, onClick = { AvatarThemeState.select(value) })
                }
            }
        }
        sections.forEach { (title, items) ->''')
sub(L,'Color(0xFFF2C94C)','Color(0xFFD99A00)')
sub(L,'Color(0xFF4ADE80)','Color(0xFF22B05B)')
print('v13 OK')

# v14: снег по всему экрану, уведомление с паузой и отключением
open(K+'AvatarSnow.kt','w',encoding='utf-8').write('''package com.v2ray.ang.ui.mobile.compose

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import kotlin.math.sin
import kotlin.random.Random

private class Flake(val x: Float, val y: Float, val radius: Float, val speed: Float, val alpha: Float)

// Canvas не перехватывает нажатия, поэтому снег можно рисовать поверх всего
@Composable
fun AvatarSnow() {
    val flakes = remember {
        List(70) {
            Flake(Random.nextFloat(), Random.nextFloat(), 0.8f + Random.nextFloat() * 1.6f,
                22f + Random.nextFloat() * 40f, 0.3f + Random.nextFloat() * 0.5f)
        }
    }
    var time by remember { mutableFloatStateOf(0f) }
    LaunchedEffect(Unit) {
        val start = withFrameNanos { it }
        while (true) withFrameNanos { time = (it - start) / 1_000_000_000f }
    }
    val color = if (LocalDarkTheme.current) Color.White else Color(0xFF7FA8E8)
    Canvas(Modifier.fillMaxSize()) {
        flakes.forEach { f ->
            val y = (f.y * size.height + time * f.speed.dp.toPx()) % size.height
            val x = f.x * size.width + sin(time * 0.9f + f.y * 20f) * 9.dp.toPx()
            drawCircle(color, f.radius.dp.toPx(), Offset(x, y), alpha = f.alpha)
        }
    }
}
''')
sub(T,'content()\n','content()\n                AvatarSnow()\n')

# заголовок «флаг страна • WI-FI», статус «Подключено», кнопки «Пауза» и «Отключить»
sub(N,'Intent(service, com.v2ray.ang.receiver.AvatarPauseReceiver::class.java), flags)','stopV2RayIntent, flags)')
sub(N,'    private var lastQueryTime = 0L\n','''    private var lastQueryTime = 0L
    private var avatarName = "Avatar VPN"
''')
sub(N,'.setContentTitle(currentConfig?.remarks ?: service.getString(R.string.app_name))','''.setContentTitle(avatarTitle(service, currentConfig?.remarks ?: service.getString(R.string.app_name)))
            .setContentText("Подключено")''')
t=open(N,encoding='utf-8').read()
t,n=re.subn(r'(?s)            \.addAction\(\n.*?restartV2RayPendingIntent\n            \)\n',lambda m:'''            .addAction(
                R.drawable.ic_delete_24dp, "Пауза",
                PendingIntent.getBroadcast(service, 3,
                    Intent(service, com.v2ray.ang.receiver.AvatarPauseReceiver::class.java), flags)
            )
            .addAction(R.drawable.ic_delete_24dp, "Отключить", stopV2RayPendingIntent)
''',t); assert n==1
open(N,'w',encoding='utf-8').write(t)
# вместо строк скорости остаётся «Подключено», заголовок следит за сменой сети
sub(N,'''            mBuilder?.setStyle(NotificationCompat.BigTextStyle().bigText(contentText))
            mBuilder?.setContentText(contentText)
''','''            getService()?.let { mBuilder?.setContentTitle(avatarTitle(it, avatarName)) }
''')
sub(N,'    /**\n     * Gets the service instance.','''    private fun avatarTitle(context: Context, name: String): String {
        avatarName = name
        val manager = context.getSystemService(Context.CONNECTIVITY_SERVICE) as android.net.ConnectivityManager
        val caps = manager.getNetworkCapabilities(manager.activeNetwork)
        val network = when {
            caps == null -> null
            caps.hasTransport(android.net.NetworkCapabilities.TRANSPORT_WIFI) -> "WI-FI"
            caps.hasTransport(android.net.NetworkCapabilities.TRANSPORT_CELLULAR) -> "Мобильная сеть"
            caps.hasTransport(android.net.NetworkCapabilities.TRANSPORT_ETHERNET) -> "LAN"
            else -> null
        }
        val title = if (network == null) name else "$name • $network"
        MmkvManager.encodeSettings("avatar_title", title)
        return title
    }

    /**
     * Gets the service instance.''')

open(J+'receiver/AvatarPauseReceiver.kt','w',encoding='utf-8').write('''package com.v2ray.ang.receiver

import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.os.Build
import androidx.core.app.NotificationCompat
import com.v2ray.ang.AppConfig
import com.v2ray.ang.R
import com.v2ray.ang.core.LauncherManager
import com.v2ray.ang.handler.MmkvManager

// «Пауза»: выключает VPN и оставляет уведомление с кнопками «Продолжить» и «Отключить»
class AvatarPauseReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        val manager = context.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
        if (intent.action == RESUME) {
            manager.cancel(ID)
            LauncherManager.startServiceFromToggle(context)
            return
        }
        if (intent.action == OFF) {
            manager.cancel(ID)
            return
        }
        context.sendBroadcast(Intent(AppConfig.BROADCAST_ACTION_SERVICE)
            .setPackage(context.packageName).putExtra("key", AppConfig.MSG_STATE_STOP))
        if (Build.VERSION.SDK_INT >= 26) manager.createNotificationChannel(
            NotificationChannel(CHANNEL, "Пауза VPN", NotificationManager.IMPORTANCE_LOW))
        fun action(code: Int, name: String) = PendingIntent.getBroadcast(context, code,
            Intent(context, AvatarPauseReceiver::class.java).setAction(name), PendingIntent.FLAG_IMMUTABLE)
        val open = PendingIntent.getActivity(context, 2,
            context.packageManager.getLaunchIntentForPackage(context.packageName) ?: Intent(), PendingIntent.FLAG_IMMUTABLE)
        manager.notify(ID, NotificationCompat.Builder(context, CHANNEL)
            .setSmallIcon(R.drawable.ic_avatar_stat)
            .setColor(0xFF0A1A55.toInt())
            .setContentTitle(MmkvManager.decodeSettingsString("avatar_title") ?: "Avatar VPN")
            .setContentText("На паузе")
            .setShowWhen(false)
            .setContentIntent(open)
            .addAction(R.drawable.ic_play_24dp, "Продолжить", action(1, RESUME))
            .addAction(R.drawable.ic_delete_24dp, "Отключить", action(4, OFF))
            .build())
    }

    companion object {
        const val ID = 4711
        private const val CHANNEL = "avatar_pause"
        private const val RESUME = "resume"
        private const val OFF = "off"
    }
}
''')
print('v14 OK')
