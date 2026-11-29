using System;
using System.Collections.Generic;
using System.IO;
using SuperFantasyKingdom.Buildings;
using UnityEngine;
using Object = UnityEngine.Object;

namespace MineshaftUpgrades
{
    internal static class MineArt
    {
        private static readonly Dictionary<(Site, int), Sprite[]> Art =
            new Dictionary<(Site, int), Sprite[]>();
        private static readonly List<Texture2D> Textures = new List<Texture2D>();
        private static readonly HashSet<MineAppearance> Active = new HashSet<MineAppearance>();

        internal static void Load()
        {
            var assembly = typeof(MineArt).Assembly;
            foreach (var site in new[] { Site.Stone, Site.Gold, Site.Ooze })
            for (int level = 2; level <= Tier.MaxLevel; level++)
            {
                using (var stream = assembly.GetManifestResourceStream($"MineshaftUpgrades.Art.{site}{level}.png"))
                using (var bytes = new MemoryStream())
                {
                    if (stream == null)
                        throw new InvalidDataException($"Missing sprite atlas for {site} level {level}.");

                    stream.CopyTo(bytes);
                    var texture = new Texture2D(64, 32, TextureFormat.RGBA32, mipChain: false)
                    {
                        filterMode = FilterMode.Point,
                        wrapMode = TextureWrapMode.Clamp
                    };
                    Textures.Add(texture);
                    if (!ImageConversion.LoadImage(texture, bytes.ToArray(), markNonReadable: true) ||
                        texture.width != 64 || texture.height != 32)
                        throw new InvalidDataException($"Invalid sprite atlas for {site} level {level}.");

                    var frames = new Sprite[2];
                    Art.Add((site, level), frames);
                    for (int frame = 0; frame < frames.Length; frame++)
                    {
                        frames[frame] = Sprite.Create(texture, new Rect(frame * 32, 0, 32, 32),
                            new Vector2(0.5f, 0.5f), 16, 0, SpriteMeshType.FullRect);
                        frames[frame].name = $"MineshaftUpgrades.{site}.{level}.{frame}";
                    }
                }
            }
        }

        internal static void Apply(BuildingVein mine, Site site, int level)
        {
            var appearance = mine.GetComponent<MineAppearance>();
            if (level == 1)
            {
                if (appearance != null)
                    appearance.Restore();
                return;
            }
            if (!Art.TryGetValue((site, level), out var frames) || mine.GetSpriteRenderer() == null)
                return;

            if (appearance == null)
            {
                appearance = mine.gameObject.AddComponent<MineAppearance>();
                Active.Add(appearance);
            }
            var wheel = site == Site.Ooze ? mine.transform.Find("Square")?.GetComponent<SpriteRenderer>() : null;
            appearance.SetTier(mine.GetSpriteRenderer(), frames, wheel);
        }

        internal static void Forget(MineAppearance appearance) => Active.Remove(appearance);

        internal static void Unload()
        {
            foreach (var appearance in new List<MineAppearance>(Active))
            {
                if (appearance == null)
                    continue;
                appearance.Restore();
                Object.Destroy(appearance);
            }
            Active.Clear();

            foreach (var frames in Art.Values)
            foreach (var frame in frames)
            {
                if (frame != null)
                    Object.Destroy(frame);
            }
            Art.Clear();

            foreach (var texture in Textures)
                Object.Destroy(texture);
            Textures.Clear();
        }
    }

    public sealed class MineAppearance : MonoBehaviour
    {
        private SpriteRenderer source;
        private SpriteRenderer poolWheel;
        private int nativeOrder;
        private int wheelOrder;
        private Sprite nativeFrame;
        private Sprite displayedFrame;
        private Sprite[] frames;

        internal void SetTier(SpriteRenderer target, Sprite[] sprites, SpriteRenderer wheel)
        {
            if (source != target || poolWheel != wheel)
            {
                Restore();
                source = target;
                poolWheel = wheel;
            }

            if (frames == null && poolWheel != null)
            {
                nativeOrder = source.sortingOrder;
                wheelOrder = poolWheel.sortingOrder;
            }

            frames = sprites;
            enabled = true;
            LateUpdate();
        }

        private void LateUpdate()
        {
            if (source == null || frames == null)
                return;

            // Native hover resets the body's order. Reapply the two offsets before rendering.
            if (poolWheel != null)
            {
                if (source.sortingOrder != nativeOrder + 1)
                    source.sortingOrder = nativeOrder + 1;
                if (poolWheel.sortingOrder != wheelOrder + 1)
                    poolWheel.sortingOrder = wheelOrder + 1;
            }

            // Track any frame the native animator wrote this update so reset can restore it.
            // Keep the native renderer's position, tint and shading.
            if (source.sprite != displayedFrame || displayedFrame == null)
                nativeFrame = source.sprite;

            displayedFrame = frames[((int)(Time.time * 3) & 1) != 0 ? 1 : 0];
            if (source.sprite != displayedFrame)
                source.sprite = displayedFrame;
        }

        internal void Restore()
        {
            if (source != null && displayedFrame != null && source.sprite == displayedFrame)
                source.sprite = nativeFrame;

            if (frames != null && poolWheel != null)
            {
                if (source != null && source.sortingOrder == nativeOrder + 1)
                    source.sortingOrder = nativeOrder;
                if (poolWheel.sortingOrder == wheelOrder + 1)
                    poolWheel.sortingOrder = wheelOrder;
            }

            nativeFrame = null;
            displayedFrame = null;
            frames = null;
            enabled = false;
        }

        private void OnDestroy()
        {
            Restore();
            MineArt.Forget(this);
        }
    }
}
